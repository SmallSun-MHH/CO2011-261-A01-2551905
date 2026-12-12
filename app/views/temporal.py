"""Tab M3 (Otomat & Chuoi ca) cho ung dung Streamlit — Task 24 (2551907)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

from m3_automata.product_minimize import chay


@st.cache_data(show_spinner=False)
def _load_json_cached(path_str: str, mtime: float) -> dict[str, Any]:
    _ = mtime
    return json.loads(Path(path_str).read_text(encoding="utf-8-sig"))


def _load_json_safe(path: Path) -> dict[str, Any]:
    if path.exists():
        return _load_json_cached(str(path), path.stat().st_mtime)
    return {}


def _set_m3_preset(seq: str) -> None:
    st.session_state["m3_seq_input"] = seq


def render_temporal_tab(repo_root: Path) -> None:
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

    thieu = [
        t
        for t, d in (
            ("m3_automata/out/product_report.json", prod_report),
            ("m3_automata/out/regular_ilp.json", reg_ilp),
            ("data/processed/m3_calibration.json", calib_m3),
            ("data/processed/m3_real_strings.json", real_strings_data),
        )
        if not d
    ]
    if thieu:
        st.error(
            "Thiếu kết quả M3: "
            + ", ".join(f"`{t}`" for t in thieu)
            + ". Chạy `python run_all.py --stage m3` rồi tải lại trang."
        )
        return

    n_min = int(st_info.get("toi_thieu", 155))
    n_reach = int(st_info.get("tich_dat_toi", 3108))
    n_theory = int(st_info.get("tich_ly_thuyet", 8352))
    n_pairs = int(mn_info.get("so_cap_phan_biet_duoc", 11935))
    max_z = int(mn_info.get("do_dai_hau_to_max", 10))
    n_inv_m3 = int(ct_info.get("so_giam_thi", 73))
    n_days_m3 = int(ct_info.get("so_ngay", 27))
    real_pass = int(lt_info.get("thoa_ca_4", kc_info.get("giam_thi_that_thoa_ca_4", 42)))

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

    k_val = ts_m3.get("k", 4)
    c_val = ts_m3.get("c", 5)
    dfa_min = _load_json_safe(repo_root / "m3_automata" / "dfa_product_min.json")
    rule_dfas = {
        "R1": _load_json_safe(repo_root / "m3_automata" / "dfa_r1.json"),
        "R2": _load_json_safe(repo_root / "m3_automata" / "dfa_r2.json"),
        "R3": _load_json_safe(repo_root / "m3_automata" / "dfa_r3.json"),
        "R4": _load_json_safe(repo_root / "m3_automata" / "dfa_r4.json"),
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
                ("R1", "MMM"),
                ("R2", "NM"),
                ("R3", "MM-MM-M"),
                ("R4", "MM-MM--MM"),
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

            accepted = chay(dfa_min, user_w)
            rule_checks = {r_code: chay(r_dfa, user_w) for r_code, r_dfa in rule_dfas.items()}
            violated_list = [r_code for r_code, ok in rule_checks.items() if not ok]

            st.metric(
                "schedule valid (DFA-accepted)",
                "VALID" if accepted else "REJECT",
                f"{len(user_w)} ngày · Vi phạm: {', '.join(violated_list) if violated_list else 'Không'}",
                delta_color="normal" if accepted else "inverse",
            )

            if accepted:
                st.success(
                    f"**VALID** — Chuỗi `{user_w}` ({len(user_w)} ngày) hợp lệ cả 4 luật R1–R4 trên DFA {n_min} trạng thái."
                )
            else:
                st.error(
                    f"**REJECT** — Vi phạm: `{', '.join(violated_list)}`"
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
                    "Kết luận": "VALID" if in_acc else "REJECT (Trap)",
                })
                q_curr = q_next
            if trace_rows:
                st.dataframe(pd.DataFrame(trace_rows), use_container_width=True, hide_index=True)

        real_strings = real_strings_data.get("strings", {})
        if real_strings:
            with st.container(border=True):
                scan_rows = []
                for cb_id, seq in sorted(real_strings.items()):
                    r1_ok = chay(rule_dfas["R1"], seq)
                    r2_ok = chay(rule_dfas["R2"], seq)
                    r3_ok = chay(rule_dfas["R3"], seq)
                    r4_ok = chay(rule_dfas["R4"], seq)
                    failed = [
                        code
                        for code, ok in (
                            ("R1", r1_ok),
                            ("R2", r2_ok),
                            ("R3", r3_ok),
                            ("R4", r4_ok),
                        )
                        if not ok
                    ]
                    scan_rows.append({
                        "Giám thị": cb_id,
                        "Số ca": sum(ch != "-" for ch in seq),
                        "Chuỗi 27 ngày": seq,
                        "R1": "✓" if r1_ok else "✗",
                        "R2": "✓" if r2_ok else "✗",
                        "R3": "✓" if r3_ok else "✗",
                        "R4": "✓" if r4_ok else "✗",
                        "Vi phạm": ", ".join(failed) if failed else "—",
                        "DFA tích": "VALID" if (r1_ok and r2_ok and r3_ok and r4_ok) else "REJECT",
                    })
                n_acc = sum(1 for r in scan_rows if r["DFA tích"] == "VALID")
                n_rej = len(scan_rows) - n_acc
                h_left, h_right = st.columns([2, 1.35])
                with h_left:
                    st.markdown(
                        f"<p class='iap-panel-title'>Kiểm tra {len(real_strings)} chuỗi thực tế ({n_days_m3} ngày)</p>"
                        f"<p class='iap-panel-desc'>{n_acc} VALID · {n_rej} REJECT trong dữ liệu Khoa</p>",
                        unsafe_allow_html=True,
                    )
                with h_right:
                    only_reject = st.toggle("Chỉ xem vi phạm", value=False, key="temporal_only_reject")
                df_scan = pd.DataFrame(scan_rows)
                if only_reject:
                    df_scan = df_scan[df_scan["DFA tích"] == "REJECT"]
                st.dataframe(df_scan, use_container_width=True, hide_index=True, height=260)

    with col_right:
        with st.container(border=True):
            st.markdown(
                "<p class='iap-panel-title'>Bốn luật hợp thức & nhân chứng tối thiểu</p>"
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
