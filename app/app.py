"""Ứng dụng Web Tương tác Module 5 (Streamlit) — Bài toán Phân công Giám thị (IAP).

Tác giả Chính (M5 Lead): Trần Anh Khôi (2551905)
Nhóm: CO2011-261-A01-2551905 · Seed chuẩn: 43003334 · Trọng số mềm: [0.71, 1.62, 1.33]

Chạy ứng dụng:
    streamlit run app/app.py
"""

from __future__ import annotations

import csv
import io
import json
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
# ROOT phải đứng TRƯỚC thư mục app/ trong sys.path. Nếu ROOT đã có sẵn nhưng nằm SAU app/
# (gặp khi chạy qua streamlit AppTest trong tools/check_m5.py), `import app` sẽ trỏ vào chính
# app/app.py thay vì gói app/ -> "'app' is not a package". Vì vậy luôn đưa ROOT lên đầu.
if str(ROOT) in sys.path:
    sys.path.remove(str(ROOT))
sys.path.insert(0, str(ROOT))

from app.views.dynamics import render_dynamics_tab
from app.views.plan import render_plan_tab


@st.cache_data(show_spinner=False)
def _load_json_cached(path_str: str, mtime: float) -> dict[str, Any]:
    """Đọc JSON có đệm st.cache_data theo mtime để tránh đọc đĩa lặp lại."""
    _ = mtime
    return json.loads(Path(path_str).read_text(encoding="utf-8-sig"))


def _load_json_safe(path: Path) -> dict[str, Any]:
    if path.exists():
        return _load_json_cached(str(path), path.stat().st_mtime)
    return {}


@st.cache_resource(show_spinner=False)
def _ensure_fast_runtime_artifacts(repo_root_str: str, seed_int: int) -> None:
    """Khởi tạo nhanh các tệp nhẹ nếu chạy trên bản clone sạch chưa chạy pipeline.

    Khi các tệp đã tồn tại sẵn trên đĩa, hàm KHÔNG thực hiện bất kỳ thao tác ghi nào
    (đảm bảo bất biến disk_write=False khi khởi chạy ứng dụng).
    """
    root = Path(repo_root_str)
    csv_path = root / "data" / "dataset.csv"
    proc_dir = root / "data" / "processed"
    m3_strings_path = proc_dir / "m3_real_strings.json"
    m3_calib_path = proc_dir / "m3_calibration.json"
    m4_params_path = proc_dir / "m4_params.json"
    m2_sol_path = root / "m2_ilp" / "out" / "solution.json"

    if (not m3_strings_path.exists() or not m3_calib_path.exists()) and csv_path.exists():
        from m3_automata.strings_from_data import run as run_m3_strings

        run_m3_strings(csv_path=csv_path, out_dir=proc_dir, quiet=True)

    if not m4_params_path.exists() and m3_strings_path.exists() and (root / "data" / "instance_slice.json").exists():
        from m4_dynamics.calibrate import run as run_m4_calibrate

        run_m4_calibrate(quiet=True)

    if not m2_sol_path.exists() and (root / "data" / "instance_slice.json").exists():
        from m2_ilp.model import build_params, solve_week
        from m2_ilp.preprocess import extract_params_from_instance, generate_location_preferences, make_rng

        inst = json.loads((root / "data" / "instance_slice.json").read_text(encoding="utf-8-sig"))
        p_obj = extract_params_from_instance(inst)
        prefs = generate_location_preferences(p_obj.I, p_obj.campuses, make_rng(seed_int))
        params = build_params(
            inst,
            {
                "I": p_obj.I,
                "J": p_obj.J,
                "capacity": p_obj.capacity,
                "busy": p_obj.busy,
                "campus": p_obj.campus,
                "preferences": prefs,
            },
        )
        sol = solve_week(params, seed_int=seed_int, verbose=False)
        m2_sol_path.parent.mkdir(parents=True, exist_ok=True)
        m2_sol_path.write_text(json.dumps(sol, ensure_ascii=False, indent=2), encoding="utf-8")


def _inject_custom_css() -> None:
    """Hệ thống thiết kế Modern Swiss Workbench — Be Vietnam Pro & JetBrains Mono."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

        :root {
            --bg-canvas: #F7F8FA;
            --bg-surface: #FFFFFF;
            --border-hairline: #E2E6EE;
            --border-strong: #CBD2DE;
            --ink-primary: #141923;
            --ink-muted: #525C6E;
            --brand: #163A6B;
            --brand-hover: #0E294D;
            --brand-tint: #EEF3FA;
            --ok: #127149;
            --danger: #C22727;
            --warn: #9A5B00;
            --font-sans: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
        }

        html, body, [class*="css"], .stMarkdown, button, input, select, textarea {
            font-family: var(--font-sans);
            color: var(--ink-primary);
        }
        code, pre, kbd, .iap-mono {
            font-family: var(--font-mono) !important;
        }

        header[data-testid="stHeader"] {
            background: rgba(247, 248, 250, 0.88);
            backdrop-filter: blur(8px);
        }
        footer {
            visibility: hidden;
        }

        .block-container {
            padding-top: 2.85rem;
            padding-bottom: 3rem;
            max-width: 1320px;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: var(--bg-surface);
            border-right: 1px solid var(--border-hairline);
        }
        section[data-testid="stSidebar"] .block-container {
            padding-top: 2rem;
        }
        .iap-side-brand {
            padding-bottom: 0.85rem;
            margin-bottom: 1rem;
            border-bottom: 1px solid var(--border-hairline);
        }
        .iap-side-title {
            font-size: 1.05rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            color: var(--ink-primary);
            margin: 0;
        }
        .iap-side-sub {
            font-size: 0.8rem;
            color: var(--ink-muted);
            margin: 0.15rem 0 0 0;
        }
        .iap-side-section {
            font-size: 0.78rem;
            font-weight: 600;
            color: var(--ink-muted);
            margin: 0.9rem 0 0.45rem 0;
        }
        .iap-ledger {
            background: var(--bg-canvas);
            border: 1px solid var(--border-hairline);
            border-radius: 8px;
            padding: 0.25rem 0.75rem;
            margin-top: 0.35rem;
        }
        .iap-ledger-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            padding: 0.48rem 0;
            border-bottom: 1px solid var(--border-hairline);
            font-size: 0.8rem;
        }
        .iap-ledger-row:last-child {
            border-bottom: none;
        }
        .iap-ledger-left {
            display: flex;
            align-items: center;
            gap: 0.45rem;
            font-weight: 600;
            color: var(--ink-primary);
        }
        .iap-dot {
            width: 7px;
            height: 7px;
            border-radius: 999px;
            display: inline-block;
            flex-shrink: 0;
        }
        .iap-dot-ok { background: var(--ok); }
        .iap-dot-warn { background: #D97706; }
        .iap-ledger-val {
            font-family: var(--font-mono);
            font-size: 0.75rem;
            color: var(--ink-muted);
            text-align: right;
        }
        .iap-side-foot {
            margin-top: 0.9rem;
            padding-top: 0.75rem;
            border-top: 1px solid var(--border-hairline);
            font-family: var(--font-mono);
            font-size: 0.74rem;
            color: var(--ink-muted);
            line-height: 1.5;
        }

        /* Editorial Workspace Header */
        .iap-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-end;
            flex-wrap: nowrap;
            gap: 1.5rem;
            padding-bottom: 0.95rem;
            margin-bottom: 1rem;
            border-bottom: 1px solid var(--border-hairline);
        }
        .iap-title-block {
            flex: 1 1 0;
            min-width: 0;
        }
        .iap-title {
            font-size: 1.65rem;
            font-weight: 700;
            letter-spacing: -0.025em;
            color: var(--ink-primary);
            margin: 0;
            line-height: 1.2;
        }
        .iap-subtitle {
            font-size: 0.9rem;
            color: var(--ink-muted);
            margin: 0.3rem 0 0 0;
            line-height: 1.45;
        }
        .iap-meta {
            flex: 0 0 auto;
            text-align: right;
            font-family: var(--font-mono);
            font-size: 0.76rem;
            color: var(--ink-muted);
            line-height: 1.55;
            white-space: nowrap;
        }

        /* Pipeline Status Strip (overrides default bulky alert fills cleanly) */
        .iap-status-anchor {
            height: 0;
            margin: 0;
            padding: 0;
        }
        div.element-container:has(.iap-status-anchor) + div[data-testid="stHorizontalBlock"] [data-testid="stAlert"] {
            background-color: var(--bg-surface) !important;
            border: 1px solid var(--border-hairline) !important;
            border-left: 3px solid var(--ok) !important;
            border-radius: 8px !important;
            padding: 0.7rem 0.95rem !important;
            color: var(--ink-primary) !important;
            box-shadow: 0 1px 2px rgba(20, 25, 35, 0.03);
            min-height: 4.35rem;
            display: flex;
            align-items: center;
        }
        div.element-container:has(.iap-status-anchor) + div[data-testid="stHorizontalBlock"] [data-testid="stAlert"] > div,
        div.element-container:has(.iap-status-anchor) + div[data-testid="stHorizontalBlock"] [data-baseweb="notification"] {
            background: transparent !important;
            border: none !important;
            padding: 0 !important;
            margin: 0 !important;
            box-shadow: none !important;
            width: 100%;
        }
        div.element-container:has(.iap-status-anchor) + div[data-testid="stHorizontalBlock"] [data-testid="stAlert"] svg {
            display: none !important;
        }
        div.element-container:has(.iap-status-anchor) + div[data-testid="stHorizontalBlock"] [data-testid="stAlert"] p {
            margin: 0 !important;
            font-size: 0.82rem;
            line-height: 1.42;
            color: var(--ink-primary);
        }

        /* Metric Cards */
        [data-testid="stMetric"] {
            background-color: var(--bg-surface);
            border: 1px solid var(--border-hairline);
            border-radius: 10px;
            padding: 0.9rem 1.05rem;
            box-shadow: 0 1px 2px rgba(20, 25, 35, 0.035);
            min-height: 7.25rem;
            height: 100%;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }
        [data-testid="stMetricLabel"] {
            font-size: 0.79rem;
            font-weight: 500;
            color: var(--ink-muted);
        }
        [data-testid="stMetricValue"] {
            font-size: 1.42rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            color: var(--ink-primary);
            font-variant-numeric: tabular-nums;
        }
        [data-testid="stMetricDelta"] > div {
            white-space: normal !important;
            overflow: visible !important;
            text-overflow: clip !important;
            line-height: 1.35;
            font-size: 0.78rem;
        }

        /* Panel Headings */
        .iap-panel-title {
            font-size: 0.98rem;
            font-weight: 600;
            color: var(--ink-primary);
            letter-spacing: -0.01em;
            margin: 0 0 0.15rem 0;
        }
        .iap-panel-desc {
            font-size: 0.82rem;
            color: var(--ink-muted);
            margin: 0 0 0.7rem 0;
            line-height: 1.45;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 1.35rem;
            border-bottom: 1px solid var(--border-hairline);
            margin-bottom: 0.85rem;
        }
        .stTabs [data-baseweb="tab"] {
            padding: 0.6rem 0.15rem;
            font-size: 0.9rem;
            font-weight: 500;
            color: var(--ink-muted);
            background: transparent !important;
            border-bottom: 2px solid transparent;
        }
        .stTabs [data-baseweb="tab"]:hover {
            color: var(--ink-primary);
        }
        .stTabs [aria-selected="true"] {
            color: var(--brand) !important;
            font-weight: 600;
        }
        .stTabs [data-baseweb="tab-highlight"] {
            background-color: var(--brand) !important;
            height: 2px !important;
        }

        /* Buttons & Inputs */
        .stButton > button, .stDownloadButton > button {
            border-radius: 6px !important;
            font-size: 0.84rem !important;
            font-weight: 500 !important;
            padding: 0.4rem 0.85rem !important;
            transition: background-color 140ms ease, border-color 140ms ease;
        }
        .stButton > button[kind="secondary"], .stDownloadButton > button {
            background-color: var(--bg-surface) !important;
            border: 1px solid var(--border-strong) !important;
            color: var(--ink-primary) !important;
        }
        .stButton > button[kind="secondary"]:hover, .stDownloadButton > button:hover {
            background-color: #F1F4F9 !important;
            border-color: #94A3B8 !important;
        }
        .stButton > button[kind="primary"] {
            background-color: var(--brand) !important;
            border-color: var(--brand) !important;
            color: #FFFFFF !important;
        }
        .stButton > button[kind="primary"]:hover {
            background-color: var(--brand-hover) !important;
            border-color: var(--brand-hover) !important;
        }
        div[data-baseweb="input"] > div,
        div[data-baseweb="select"] > div {
            border-radius: 6px !important;
        }

        @media (max-width: 960px) {
            .iap-header { flex-wrap: wrap; align-items: flex-start; gap: 0.5rem; }
            .iap-meta { text-align: left; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _set_m3_preset(seq: str) -> None:
    st.session_state["m3_seq_input"] = seq


@st.cache_data(show_spinner=False)
def _build_instance_from_uploaded_csv(csv_bytes: bytes, seed_int: int) -> dict[str, Any]:
    """Dựng lát dữ liệu trong bộ nhớ từ tệp CSV người dùng tải lên (không ghi đè data/)."""
    from m1_logic.slice_builder import build_instance, find_peak_date

    text = csv_bytes.decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(text)))
    if not rows:
        raise ValueError("Tệp CSV rỗng hoặc không có dòng dữ liệu hợp lệ.")
    peak_date = find_peak_date(rows)
    return build_instance(rows, peak_date, seed_int)


def _render_temporal_fallback(repo_root: Path) -> None:
    """Trình hiển thị dự phòng (fallback) cho Tab 2 (M3 Automata) khi chờ Trần Tuấn Kiệt (2551907)
    nộp tệp `app/views/temporal.py` (Task 24). Khi `app/views/temporal.py` có mặt, `app.py` sẽ
    tự động chuyển sang gọi `render_temporal_tab(repo_root)` của Kiệt."""
    m3_out = repo_root / "m3_automata" / "out"
    prod_report = _load_json_safe(m3_out / "product_report.json")
    reg_ilp = _load_json_safe(m3_out / "regular_ilp.json")
    calib_m3 = _load_json_safe(repo_root / "data" / "processed" / "m3_calibration.json")
    real_strings_data = _load_json_safe(repo_root / "data" / "processed" / "m3_real_strings.json")

    st_info = prod_report.get("so_trang_thai", {})
    kc_info = prod_report.get("kiem_chung", {})
    mn_info = kc_info.get("myhill_nerode", {})
    ts_m3 = calib_m3.get("tham_so", {"k": 4, "c": 5})
    ct_info = reg_ilp.get("chan_troi", {})
    lt_info = reg_ilp.get("lich_that", {})
    ilp_info = reg_ilp.get("lich_ilp", {})

    # Tuần 12: thiếu kết quả thật thì báo lỗi, không hiển thị số mặc định viết tay.
    thieu = [t for t, d in (("m3_automata/out/product_report.json", prod_report),
                            ("m3_automata/out/regular_ilp.json", reg_ilp),
                            ("data/processed/m3_calibration.json", calib_m3),
                            ("data/processed/m3_real_strings.json", real_strings_data)) if not d]
    if thieu:
        st.error("Thiếu kết quả M3: " + ", ".join(f"`{t}`" for t in thieu)
                 + ". Chạy `python run_all.py --stage m3` rồi tải lại trang.")
        return

    n_min = int(st_info.get("toi_thieu", 155))
    n_reach = int(st_info.get("tich_dat_toi", 3108))
    n_theory = int(st_info.get("tich_ly_thuyet", 8352))
    n_pairs = int(mn_info.get("so_cap_phan_biet_duoc", 11935))
    max_z = int(mn_info.get("do_dai_hau_to_max", 10))
    n_inv_m3 = int(ct_info.get("so_giam_thi", 73))
    n_days_m3 = int(ct_info.get("so_ngay", 27))
    real_pass = int(lt_info.get("thoa_ca_4", kc_info.get("giam_thi_that_thoa_ca_4", 42)))

    # Hàng KPI M3 lấy động từ product_report.json & regular_ilp.json
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Bảng chữ cái Σ", "{M, A, N, -}", "Sáng · Chiều · Đêm · Nghỉ", delta_color="off")
    c2.metric(
        "DFA tích tối thiểu",
        f"{n_min} trạng thái",
        f"{n_theory:,} → {n_reach:,} → {n_min} ({n_pairs:,} cặp MN)",
        delta_color="off",
    )
    c3.metric(
        f"Lịch thật ({n_inv_m3} × {n_days_m3} ngày)",
        f"{real_pass}/{n_inv_m3} đạt 4 luật",
        f"ILP + DFA: {n_inv_m3}/{n_inv_m3} (0 vi phạm)",
        delta_color="normal",
    )
    c4.metric(
        "Tối ưu ILP + AddAutomaton",
        f"t* = {reg_ilp.get('pha1', {}).get('t_sao', 7)} · L1 = {reg_ilp.get('pha2', {}).get('lech_L1', 34)}",
        f"Gốc: t={lt_info.get('chi_so', {}).get('tai_lon_nhat', 9)}, L1={lt_info.get('chi_so', {}).get('lech_L1_quanh_q', 86)}",
        delta_color="off",
    )

    st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)
    col_left, col_right = st.columns([1.15, 1])

    from m3_automata.product_minimize import chay

    k_val = ts_m3.get("k", 4)
    c_val = ts_m3.get("c", 5)
    dfa_min = _load_json_safe(repo_root / "m3_automata" / "dfa_product_min.json")
    rule_dfas = {
        "R1 (≤ 2 ngày làm liên tiếp)": _load_json_safe(repo_root / "m3_automata" / "dfa_r1.json"),
        "R2 (Sau ca Đêm N phải nghỉ -)": _load_json_safe(repo_root / "m3_automata" / "dfa_r2.json"),
        f"R3 (≤ {k_val} ca trong cửa sổ 7 ngày)": _load_json_safe(repo_root / "m3_automata" / "dfa_r3.json"),
        f"R4 (|#M − #A| ≤ {c_val} mọi tiền tố)": _load_json_safe(repo_root / "m3_automata" / "dfa_r4.json"),
    }

    with col_left:
        with st.container(border=True):
            st.markdown(
                "<p class='iap-panel-title'>Kiểm tra chuỗi ca trực tương tác</p>"
                "<p class='iap-panel-desc'>Kiểm chứng chuỗi <code>w ∈ {M, A, N, -}*</code> trên DFA tích tối thiểu và truy vết từng bước chuyển trạng thái.</p>",
                unsafe_allow_html=True,
            )
            if "m3_seq_input" not in st.session_state:
                st.session_state["m3_seq_input"] = "MM-MM-M-NM"

            pcols = st.columns(5)
            presets = [
                ("Hợp lệ", "MM--AA-N-M"),
                ("Lỗi R1", "MMM"),
                ("Lỗi R2", "NM"),
                ("Lỗi R3", "MM-MM-M"),
                ("Lỗi R4", "MM-MM--MM"),
            ]
            for idx, (label, seq_val) in enumerate(presets):
                pcols[idx].button(
                    label,
                    key=f"m3_preset_{idx}",
                    on_click=_set_m3_preset,
                    args=(seq_val,),
                    use_container_width=True,
                    help=f"Nạp mẫu `{seq_val}`",
                )

            st.text_input(
                "Chuỗi ca theo ngày (M = Sáng, A = Chiều, N = Đêm, - = Nghỉ)",
                key="m3_seq_input",
            )
            user_w = str(st.session_state.get("m3_seq_input", "")).strip().upper()

            invalid_chars = [ch for ch in user_w if ch not in {"M", "A", "N", "-"}]
            if invalid_chars:
                st.error(f"Chuỗi chứa ký tự ngoài Σ = {{M, A, N, -}}: `{invalid_chars}`")
            else:
                accepted = chay(dfa_min, user_w)
                rule_checks = {r_name: chay(r_dfa, user_w) for r_name, r_dfa in rule_dfas.items()}
                if accepted:
                    st.success(
                        f"**ACCEPT** — Chuỗi `{user_w}` ({len(user_w)} ngày) hợp lệ cả 4 luật R1–R4 trên DFA {n_min} trạng thái."
                    )
                else:
                    failed_rules = [k for k, v in rule_checks.items() if not v]
                    st.error(
                        f"**REJECT** — Vi phạm: `{', '.join(failed_rules)}`"
                    )
                trace_rows = []
                q_curr = dfa_min["start"]
                acc_set = set(dfa_min["accepting"])
                for idx, ch in enumerate(user_w):
                    q_next = dfa_min["transitions"][q_curr][ch]
                    in_acc = q_next in acc_set
                    trace_rows.append({
                        "Ngày": idx + 1,
                        "Ca": ch,
                        "Trước": q_curr,
                        "Sau δ(q, σ)": q_next,
                        "Kết luận": "ACCEPT" if in_acc else "REJECT (Trap)",
                    })
                    q_curr = q_next
                if trace_rows:
                    st.dataframe(pd.DataFrame(trace_rows), use_container_width=True, hide_index=True)

        # Bảng quét chuỗi thật từ m3_real_strings.json
        real_strings = real_strings_data.get("strings", {})
        if real_strings:
            with st.container(border=True):
                scan_rows = []
                for cb_id, seq in sorted(real_strings.items()):
                    r1_ok = chay(rule_dfas["R1 (≤ 2 ngày làm liên tiếp)"], seq)
                    r2_ok = chay(rule_dfas["R2 (Sau ca Đêm N phải nghỉ -)"], seq)
                    r3_ok = chay(rule_dfas[f"R3 (≤ {k_val} ca trong cửa sổ 7 ngày)"], seq)
                    r4_ok = chay(rule_dfas[f"R4 (|#M − #A| ≤ {c_val} mọi tiền tố)"], seq)
                    scan_rows.append({
                        "Giám thị": cb_id,
                        "Chuỗi 27 ngày": seq,
                        "R1": "✓" if r1_ok else "✗",
                        "R2": "✓" if r2_ok else "✗",
                        "R3": "✓" if r3_ok else "✗",
                        "R4": "✓" if r4_ok else "✗",
                        "DFA tích": "ACCEPT" if (r1_ok and r2_ok and r3_ok and r4_ok) else "REJECT",
                    })
                n_acc = sum(1 for r in scan_rows if r["DFA tích"] == "ACCEPT")
                n_rej = len(scan_rows) - n_acc
                h_left, h_right = st.columns([2, 1.35])
                with h_left:
                    st.markdown(
                        f"<p class='iap-panel-title'>Kiểm tra {len(real_strings)} chuỗi thực tế ({n_days_m3} ngày)</p>"
                        f"<p class='iap-panel-desc'>{n_acc} ACCEPT · {n_rej} REJECT trong dữ liệu Khoa</p>",
                        unsafe_allow_html=True,
                    )
                with h_right:
                    only_reject = st.toggle("Chỉ xem vi phạm", value=False)
                df_scan = pd.DataFrame(scan_rows)
                if only_reject:
                    df_scan = df_scan[df_scan["DFA tích"] == "REJECT"]
                st.dataframe(df_scan, use_container_width=True, hide_index=True, height=260)

    with col_right:
        with st.container(border=True):
            st.markdown(
                "<p class='iap-panel-title'>Bốn luật hợp thức &amp; nhân chứng tối thiểu</p>"
                "<p class='iap-panel-desc'>Mỗi luật đều cần thiết — bỏ bất kỳ luật nào đều lọt chuỗi vi phạm.</p>",
                unsafe_allow_html=True,
            )
            tung_dfa = st_info.get("tung_dfa", {"r1": 4, "r2": 3, "r3": 58, "r4": 12})
            luat_thua = prod_report.get("luat_thua", {})
            df_rules = pd.DataFrame([
                {
                    "Luật": "R1",
                    "Nội dung": "≤ 2 ngày làm liên tiếp",
                    "Số TT": tung_dfa.get("r1", 4),
                    "Mẫu chặn": luat_thua.get("r1", {}).get("chuoi_chi_luat_nay_cam", "MMM"),
                },
                {
                    "Luật": "R2",
                    "Nội dung": "Sau ca N phải nghỉ (-)",
                    "Số TT": tung_dfa.get("r2", 3),
                    "Mẫu chặn": luat_thua.get("r2", {}).get("chuoi_chi_luat_nay_cam", "NM"),
                },
                {
                    "Luật": "R3",
                    "Nội dung": f"≤ {k_val} ca / cửa sổ 7 ngày",
                    "Số TT": tung_dfa.get("r3", 58),
                    "Mẫu chặn": luat_thua.get("r3", {}).get("chuoi_chi_luat_nay_cam", "MM-MM-M"),
                },
                {
                    "Luật": "R4",
                    "Nội dung": f"|#M − #A| ≤ {c_val} mọi tiền tố",
                    "Số TT": tung_dfa.get("r4", 12),
                    "Mẫu chặn": luat_thua.get("r4", {}).get("chuoi_chi_luat_nay_cam", "MM-MM--MM"),
                },
            ])
            st.dataframe(df_rules, use_container_width=True, hide_index=True)

        with st.container(border=True):
            st.markdown(
                "<p class='iap-panel-title'>Đối sánh Lịch thật vs ILP + AddAutomaton</p>"
                "<p class='iap-panel-desc'>Tích hợp DFA trực tiếp vào bộ giải CP-SAT trên toàn bộ kỳ thi.</p>",
                unsafe_allow_html=True,
            )
            lt_vp = lt_info.get("vi_pham", {})
            ilp_vp = ilp_info.get("vi_pham", {})
            lt_cs = lt_info.get("chi_so", {})
            ilp_cs = ilp_info.get("chi_so", {})
            df_m3_cmp = pd.DataFrame([
                {"Chỉ số": "Vi phạm R1 / R2 / R3 / R4", "Lịch thật": f"{lt_vp.get('R1',28)} / {lt_vp.get('R2',4)} / {lt_vp.get('R3',3)} / {lt_vp.get('R4',2)}", "ILP + DFA": f"{ilp_vp.get('R1',0)} / {ilp_vp.get('R2',0)} / {ilp_vp.get('R3',0)} / {ilp_vp.get('R4',0)}"},
                {"Chỉ số": "Giám thị thỏa cả 4 luật", "Lịch thật": f"{real_pass} / {n_inv_m3}", "ILP + DFA": f"{n_inv_m3} / {n_inv_m3}"},
                {"Chỉ số": "Tải lớn nhất (ngày làm)", "Lịch thật": str(lt_cs.get("tai_lon_nhat", 9)), "ILP + DFA": str(ilp_cs.get("tai_lon_nhat", 7))},
                {"Chỉ số": "Khoảng tải (max − min)", "Lịch thật": str(lt_cs.get("khoang_tai", 7)), "ILP + DFA": str(ilp_cs.get("khoang_tai", 1))},
                {"Chỉ số": "Độ lệch L1 quanh q = 6", "Lịch thật": str(lt_cs.get("lech_L1_quanh_q", 86)), "ILP + DFA": str(ilp_cs.get("lech_L1_quanh_q", 34))},
            ])
            st.dataframe(df_m3_cmp, use_container_width=True, hide_index=True)

        if mn_info:
            with st.container(border=True):
                st.markdown(
                    "<p class='iap-panel-title'>Chứng minh tối tiểu Myhill–Nerode</p>",
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f"Toàn bộ **{mn_info.get('so_cap_phan_biet_duoc', 11935):,}/{mn_info.get('tong_cap_trang_thai', 11935):,}** "
                    f"cặp trạng thái của DFA {n_min} trạng thái đều phân biệt được bằng hậu tố độ dài ≤ `{max_z}` "
                    f"(`{mn_info.get('so_nhan_chung_sai', 0)}` lỗi). Khớp vị từ độc lập trên "
                    f"`{kc_info.get('so_chuoi_vet_can', 87381):,}` chuỗi độ dài ≤ 8 và `{kc_info.get('so_chuoi_that', 73)}` chuỗi thực tế."
                )
                st.caption("Tự động nhường quyền cho `app/views/temporal.py` (Task 24) khi tệp có mặt.")


def main() -> None:
    st.set_page_config(
        page_title="Phân công Giám thị — CO2011 IAP",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _inject_custom_css()

    seed_path = ROOT / "data" / "seed.txt"
    seed_int = int(seed_path.read_text(encoding="utf-8-sig").strip()) if seed_path.exists() else 43003334
    _ensure_fast_runtime_artifacts(str(ROOT), seed_int)

    m1_core = _load_json_safe(ROOT / "m1_logic" / "out" / "unsat_core.json")
    m2_sol = _load_json_safe(ROOT / "m2_ilp" / "out" / "solution.json")
    m3_prod = _load_json_safe(ROOT / "m3_automata" / "out" / "product_report.json")
    m3_ilp = _load_json_safe(ROOT / "m3_automata" / "out" / "regular_ilp.json")
    m4_sim = _load_json_safe(ROOT / "m4_dynamics" / "out" / "simulation.json")
    eq_m4 = m4_sim.get("equilibrium_verification", {})

    custom_instance: dict[str, Any] | None = None

    # ---- Sidebar gọn, tối giản ----
    with st.sidebar:
        st.markdown(
            """
            <div class="iap-side-brand">
                <p class="iap-side-title">CO2011 · IAP Workbench</p>
                <p class="iap-side-sub">Bài toán Phân công Giám thị · HCMUT</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("<div class='iap-side-section'>Nguồn dữ liệu</div>", unsafe_allow_html=True)
        data_source = st.radio(
            "Bộ dữ liệu phân công",
            options=["Dữ liệu chuẩn Khoa", "Tải lên tệp CSV mới"],
            index=0,
            label_visibility="collapsed",
        )
        if data_source == "Tải lên tệp CSV mới":
            uploaded = st.file_uploader(
                "Tải tệp CSV đúng định dạng cột của Khoa:",
                type=["csv"],
                help="Cần các cột: Ngày, GIỜ, MS Ca thi, Ca thi, Cơ sở, MS của CÁN BỘ COI THI.",
            )
            if uploaded is not None:
                try:
                    custom_instance = _build_instance_from_uploaded_csv(uploaded.getvalue(), seed_int)
                    meta = custom_instance["meta"]
                    st.success(
                        f"Đã nạp CSV: `{meta['date']}` · {meta['num_invigilators']} GT · {meta['num_shifts']} ca"
                    )
                except Exception as exc:
                    st.error(f"Không đọc được CSV: {exc}")

        st.markdown("<div class='iap-side-section'>Tình trạng Pipeline</div>", unsafe_allow_html=True)
        m1_val = (
            f"{'SAT' if m1_core.get('lat_nguyen_ban_sat') else 'UNSAT'} · MUS {len(m1_core.get('unsat_core', []))}"
            if m1_core else "Chưa chạy"
        )
        m2_val = f"t*={m2_sol.get('t_star')} · {m2_sol.get('objective')}" if m2_sol else "Chưa chạy"
        m3_val = (
            f"{m3_prod.get('so_trang_thai', {}).get('toi_thieu')} TT"
            if m3_prod else "Chưa chạy"
        )
        m4_val = (
            f"err {float(eq_m4.get('max_abs_err_to_F_star', float('nan'))):.1e}"
            if eq_m4 else "Chưa chạy"
        )
        ledger_items = [
            ("M1 Logic", m1_val, bool(m1_core)),
            ("M2 ILP", m2_val, bool(m2_sol)),
            ("M3 DFA", m3_val, bool(m3_prod)),
            ("M4 Động lực", m4_val, bool(eq_m4)),
            ("M5 Web UI", "Sẵn sàng", True),
        ]
        rows_html = "".join(
            f"<div class='iap-ledger-row'>"
            f"<span class='iap-ledger-left'><span class='iap-dot {'iap-dot-ok' if is_ok else 'iap-dot-warn'}'></span>{lbl}</span>"
            f"<span class='iap-ledger-val'>{val}</span>"
            f"</div>"
            for lbl, val, is_ok in ledger_items
        )
        st.markdown(f"<div class='iap-ledger'>{rows_html}</div>", unsafe_allow_html=True)
        st.markdown(
            f"<div class='iap-side-foot'>Mã nhóm: CO2011-261-A01-2551905<br>"
            f"Seed: {seed_int} · Trọng số: [0.71, 1.62, 1.33]</div>",
            unsafe_allow_html=True,
        )

    st.markdown(
        f"""
        <div class="iap-header">
            <div class="iap-title-block">
                <h1 class="iap-title">Phân công Giám thị</h1>
                <p class="iap-subtitle">Hệ thống mô hình hóa toán học CO2011 — tích hợp Logic, Quy hoạch nguyên, Otomat và Động lực học</p>
            </div>
            <div class="iap-meta">
                <div>CO2011-261-A01-2551905</div>
                <div>Seed {seed_int} · w = [0.71, 1.62, 1.33]</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ---- Thanh tổng hợp 4 cờ hợp lệ trên cùng 1 trang (suy từ file thật, không ghi cứng) ----
    st.markdown("<div class='iap-status-anchor'></div>", unsafe_allow_html=True)
    b1, b2, b3, b4 = st.columns(4)
    if m1_core:
        b1.success(
            f"**M1 Logic**\n\n{'SAT' if m1_core.get('lat_nguyen_ban_sat') else 'UNSAT'} · "
            f"MUS {len(m1_core.get('unsat_core', []))} nhóm"
        )
    else:
        b1.warning("**M1 Logic**\n\nChưa có `unsat_core.json`")
    if m2_sol:
        b2.success(f"**M2 ILP**\n\nt* = {m2_sol.get('t_star')} · Mục tiêu {m2_sol.get('objective')}")
    else:
        b2.warning("**M2 ILP**\n\nChưa có `solution.json`")
    if m3_ilp:
        m3_ok = len(m3_ilp.get("loi", [])) == 0
        n_gt = m3_ilp.get("chan_troi", {}).get("so_giam_thi")
        if m3_ok:
            b3.success(f"**M3 Temporal**\n\nDFA đạt chuẩn · {n_gt}/{n_gt} giám thị")
        else:
            b3.error(f"**M3 Temporal**\n\nPhát hiện {len(m3_ilp.get('loi', []))} lỗi")
    else:
        b3.warning("**M3 Temporal**\n\nChưa có `regular_ilp.json`")
    if eq_m4:
        b4.success(
            f"**M4 Dynamics**\n\nF* = {eq_m4.get('F_star_analytical', float('nan')):.4f} · "
            f"sai số {float(eq_m4.get('max_abs_err_to_F_star', float('nan'))):.1e}"
        )
    else:
        b4.warning("**M4 Dynamics**\n\nChưa có `simulation.json`")

    tab1, tab2, tab3 = st.tabs([
        "Phân công & Xung đột (M1–M2)",
        "Chuỗi ca & Otomat (M3)",
        "Động lực Mệt mỏi (M4)",
    ])

    with tab1:
        render_plan_tab(ROOT, seed_int=seed_int, custom_instance=custom_instance)

    with tab2:
        try:
            from app.views.temporal import render_temporal_tab  # type: ignore
            render_temporal_tab(ROOT)
        except ImportError:
            _render_temporal_fallback(ROOT)

    with tab3:
        render_dynamics_tab(ROOT)


if __name__ == "__main__":
    main()
