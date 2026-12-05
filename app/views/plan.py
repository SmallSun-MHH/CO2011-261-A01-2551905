"""Tab 1 (M5) — Lịch Phân Công & Chẩn Đoán Xung Đột (M1 SAT/MUS + M2 CP-SAT vs Baseline).

Tác giả Chính: Trần Bùi Bảo Long (2551909) · Phối hợp: Trần Anh Khôi (2551905)
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

from m1_logic.cnf_encoder import solve_sat
from m2_ilp.baseline import chi_so, trich_baseline
from m2_ilp.model import build_params, solve_week
from m2_ilp.preprocess import (
    extract_params_from_instance,
    generate_location_preferences,
    make_rng,
)


@st.cache_data(show_spinner=False)
def _load_json_cached(path_str: str, mtime: float) -> dict[str, Any]:
    _ = mtime
    return json.loads(Path(path_str).read_text(encoding="utf-8-sig"))


def _load_json_safe(path: Path) -> dict[str, Any]:
    if path.exists():
        return _load_json_cached(str(path), path.stat().st_mtime)
    return {}


@st.cache_data(show_spinner=False)
def _prepare_params_in_memory(instance_json: str, seed_int: int) -> dict[str, Any]:
    """Dựng dict params M2 hoàn toàn trong bộ nhớ (có cache, KHÔNG ghi đè đĩa mỗi lần rerun)."""
    instance = json.loads(instance_json)
    p_obj = extract_params_from_instance(instance)
    prefs = generate_location_preferences(p_obj.I, p_obj.campuses, make_rng(seed_int))
    m2_data = {
        "I": p_obj.I,
        "J": p_obj.J,
        "capacity": p_obj.capacity,
        "busy": p_obj.busy,
        "campus": p_obj.campus,
        "preferences": prefs,
    }
    return build_params(instance, m2_data)


@st.cache_data(show_spinner=False)
def _run_sat_cached(instance_json: str) -> dict[str, Any]:
    return solve_sat(json.loads(instance_json))


@st.cache_data(show_spinner=False)
def _solve_scenario_cached(
    instance_json: str,
    seed_int: int,
    unavailable_tuple: tuple[str, ...],
    custom_max_load: int,
) -> dict[str, Any]:
    base_params = _prepare_params_in_memory(instance_json, seed_int)
    sim_params = copy.deepcopy(base_params)
    for i_id in sim_params["I"]:
        sim_params["max_load"][i_id] = int(custom_max_load)
    for s_id in unavailable_tuple:
        for j_id in sim_params["J"]:
            sim_params["busy"][f"{s_id}|{j_id}"] = True
    return solve_week(sim_params, seed_int=seed_int, verbose=False)


def render_plan_tab(
    repo_root: Path,
    seed_int: int = 43003334,
    custom_instance: dict[str, Any] | None = None,
) -> None:
    """Hiển thị Tab 1: Kết quả M1 (SAT/UNSAT/MUS) và M2 (CP-SAT 2 pha vs Lịch gốc)."""
    inst_path = repo_root / "data" / "instance_slice.json"
    m1_mus_path = repo_root / "m1_logic" / "out" / "unsat_core.json"
    m2_sol_path = repo_root / "m2_ilp" / "out" / "solution.json"

    using_custom = custom_instance is not None
    instance = custom_instance if using_custom else _load_json_safe(inst_path)
    m1_mus = {} if using_custom else _load_json_safe(m1_mus_path)
    precomputed_m2 = {} if using_custom else _load_json_safe(m2_sol_path)

    if not instance:
        st.error("Chưa tìm thấy `data/instance_slice.json`. Hãy chạy `python run_all.py --seed 43003334` trước.")
        return

    if not using_custom and not m1_mus:
        # Tuần 12: không hiển thị "SAT", N*=14… mặc định khi chưa có kết quả M1 thật.
        st.error("Chưa có `m1_logic/out/unsat_core.json`. Chạy `python run_all.py --stage m1` rồi tải lại trang.")
        return

    instance_json = json.dumps(instance, ensure_ascii=False, sort_keys=True)
    base_params = _prepare_params_in_memory(instance_json, seed_int)

    if precomputed_m2 and not using_custom:
        m2_sol = precomputed_m2
    else:
        m2_sol = _solve_scenario_cached(instance_json, seed_int, (), 2)

    base_metrics = chi_so(base_params, trich_baseline(instance), seed_int)

    # ---- Hàng KPI tổng hợp M1 & M2 ----
    c1, c2, c3, c4 = st.columns(4)
    if using_custom:
        sat_live = _run_sat_cached(instance_json)
        c1.metric(
            "Khả thi Logic (M1)",
            f"{sat_live['status']} (CSV tải lên)",
            f"{sat_live['stats']['num_vars']} biến · {sat_live['stats']['num_clauses']} mệnh đề",
            delta_color="off",
        )
    else:
        sat_ok = m1_mus.get("lat_nguyen_ban_sat", True)
        mus_list = m1_mus.get("unsat_core", [])
        n_star = m1_mus.get("phep_siet", {}).get("nguong_N_sao", 14)
        n_busy = m1_mus.get("busy_suy_ra_tu_baseline", len(instance.get("busy", [])))
        c1.metric(
            "Khả thi Logic (M1)",
            f"{'SAT' if sat_ok else 'UNSAT'} (5/5 Cứng)",
            f"Busy = {n_busy} cặp · MUS = {len(mus_list)} nhóm (N* = {n_star}/18)",
            delta_color="off",
        )
    base_obj = float(base_metrics.get("phat_co_trong_so", 7.74))
    sol_obj = float(m2_sol.get("objective", 3.99))
    c2.metric(
        "Mục tiêu Pha 2",
        f"{sol_obj:.2f}",
        f"-{base_obj - sol_obj:.2f} so với Lịch gốc ({base_obj:.2f})",
        delta_color="inverse",
    )
    f_info = m2_sol.get("fairness", {})
    c3.metric(
        "Tải cực đại t*",
        f"{m2_sol.get('t_star', 2)} ca/người",
        f"Khoảng tải {f_info.get('tai_nho_nhat', 1)}–{f_info.get('tai_lon_nhat', 2)} ca · L1 = {f_info.get('lech_L1_quanh_q', 3)}",
        delta_color="off",
    )
    s_info = m2_sol.get("soft", {})
    c4.metric(
        "Vi phạm mềm S1 / S2",
        f"S1 = {s_info.get('vi_pham_S1_loc', 0)} · S2 = {s_info.get('vi_pham_S2_load', 0)}",
        "w_loc=0.71 · w_load=1.62 · w_fair=1.33",
        delta_color="off",
    )

    st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)

    # ---- Khu vực thử nghiệm kịch bản tương tác trực tiếp (What-if Scenario) ----
    with st.container(border=True):
        st.markdown(
            "<p class='iap-panel-title'>Mô phỏng kịch bản What-If</p>"
            "<p class='iap-panel-desc'>Chọn ≥ 4 giám thị (ví dụ <code>CB003</code>, <code>CB005</code>, <code>CB007</code>, <code>CB010</code>) để kiểm chứng ngưỡng vô nghiệm <code>N* = 14/18</code>.</p>",
            unsafe_allow_html=True,
        )
        col_cfg1, col_cfg2 = st.columns([2, 1])
        with col_cfg1:
            unavailable_staff = st.multiselect(
                "Giám thị vắng mặt đột xuất (khóa Busy = True mọi ca):",
                options=base_params["I"],
                default=[],
                help="Khung 13g00 cần tổng cộng 15 giám thị ở 2 ca trùng giờ (CS1: 1, CS2: 14). Khi khóa từ 4 giám thị trở lên (chỉ còn <= 14 người rảnh), bài toán chuyển sang INFEASIBLE.",
            )
        with col_cfg2:
            custom_max_load = st.slider(
                "Ngưỡng tải mềm MaxLoad (ca/ngày):",
                min_value=1,
                max_value=3,
                value=2,
                step=1,
                help="Ngưỡng mềm S2 phạt khi số ca của một giám thị vượt quá MaxLoad.",
            )

    is_default_scenario = (not unavailable_staff) and (int(custom_max_load) == 2)
    if is_default_scenario:
        live_sol = m2_sol
        sim_params = base_params
    else:
        live_sol = _solve_scenario_cached(
            instance_json, seed_int, tuple(sorted(unavailable_staff)), int(custom_max_load)
        )
        sim_params = copy.deepcopy(base_params)
        for i_id in sim_params["I"]:
            sim_params["max_load"][i_id] = int(custom_max_load)
        for s_id in unavailable_staff:
            for j_id in sim_params["J"]:
                sim_params["busy"][f"{s_id}|{j_id}"] = True

    if not live_sol.get("feasible", False):
        st.error(
            f"**Kịch bản VÔ NGHIỆM ({live_sol.get('status')}):** "
            f"Khi {len(unavailable_staff)} giám thị vắng mặt ({', '.join(unavailable_staff)}), "
            f"5 ràng buộc cứng (H1–H5) mâu thuẫn! Hai ca trùng giờ lúc 13g00 "
            f"(`20260528_3@Cơ sở 1` cần 1 và `20260528_3@Cơ sở 2` cần 14) đòi hỏi ít nhất **15 giám thị khác nhau**, "
            f"trong khi số giám thị khả dụng còn lại ({len(base_params['I']) - len(unavailable_staff)} người) hoặc bị kẹt lịch bận H2 không đáp ứng đủ."
        )
    else:
        if not is_default_scenario:
            st.success(
                f"**Kịch bản KHẢ THI ({live_sol['status']})** · "
                f"Giải trong `{live_sol['runtime_s']*1000:.1f} ms` · "
                f"Min-max `t* = {live_sol['t_star']}` · "
                f"Mục tiêu `{live_sol['objective']:.2f}` · "
                f"5/5 Ràng buộc cứng: **{'ĐẠT' if live_sol['kiem_rang_buoc_cung']['tat_ca_dat'] else 'HỎNG'}**"
            )

        # ---- Hiển thị Ma trận phân công ----
        with st.container(border=True):
            assigned_set = {(i, j) for i, j in live_sol["assignment"]}
            rows = []
            for i_id in sim_params["I"]:
                pref_c = sim_params["preferences"].get(i_id, {}).get("prefer_campus")
                pref_label = pref_c if pref_c else "Linh hoạt (cả 2 CS)"
                row_data: dict[str, Any] = {
                    "Giám thị": i_id,
                    "Nguyện vọng": pref_label,
                    "Trạng thái": "Nghỉ đột xuất" if i_id in unavailable_staff else "Sẵn sàng",
                }
                for j_id in sim_params["J"]:
                    campus_j = sim_params["campus"].get(j_id, "")
                    is_busy = sim_params["busy"].get(f"{i_id}|{j_id}", False)
                    if (i_id, j_id) in assigned_set:
                        match_flag = "✓" if (pref_c is None or campus_j == pref_c) else "✓ (khác CS)"
                        row_data[f"{j_id} ({campus_j})"] = match_flag
                    elif is_busy:
                        row_data[f"{j_id} ({campus_j})"] = "Bận (H2)"
                    else:
                        row_data[f"{j_id} ({campus_j})"] = "—"
                row_data["Tổng tải (ca)"] = int(live_sol["load"].get(i_id, 0))
                rows.append(row_data)

            df_assign = pd.DataFrame(rows)
            hdr_l, hdr_r = st.columns([4.2, 1])
            with hdr_l:
                st.markdown(
                    "<p class='iap-panel-title'>Ma trận phân công giám thị × ca thi</p>"
                    "<p class='iap-panel-desc'>Biến nhị phân <code>x[i, j] ∈ {0, 1}</code> thỏa 5/5 ràng buộc cứng trên 18 giám thị và 6 ca.</p>",
                    unsafe_allow_html=True,
                )
            with hdr_r:
                st.download_button(
                    label="Tải xuống CSV",
                    data=df_assign.to_csv(index=False).encode("utf-8-sig"),
                    file_name="iap_schedule_plan.csv",
                    mime="text/csv",
                    use_container_width=True,
                )
            st.dataframe(df_assign, use_container_width=True, hide_index=True)

        # ---- Đối sánh trực quan CP-SAT vs Lịch gốc (Baseline) ----
        with st.container(border=True):
            st.markdown(
                "<p class='iap-panel-title'>Đối sánh phân phối tải: CP-SAT 2 pha vs Lịch gốc</p>"
                "<p class='iap-panel-desc'>Cân bằng tải giữa 18 giám thị: giảm tải cực đại từ 3 xuống 2 ca, tổng mục tiêu Pha 2 từ 7.74 xuống 3.99.</p>",
                unsafe_allow_html=True,
            )
            col_b1, col_b2 = st.columns([1.3, 1])
            with col_b1:
                long_rows = []
                for i_id in sim_params["I"]:
                    long_rows.append({
                        "inv": i_id,
                        "method": "CP-SAT 2 pha",
                        "shifts": int(live_sol["load"].get(i_id, 0)),
                    })
                    long_rows.append({
                        "inv": i_id,
                        "method": "Lịch gốc",
                        "shifts": int(base_metrics["tai"].get(i_id, 0)),
                    })
                st.vega_lite_chart(
                    pd.DataFrame(long_rows),
                    {
                        "background": "transparent",
                        "mark": {"type": "bar", "cornerRadiusTopLeft": 2, "cornerRadiusTopRight": 2},
                        "height": 290,
                        "config": {
                            "view": {"stroke": "transparent"},
                            "axis": {
                                "labelFont": "Be Vietnam Pro, sans-serif",
                                "titleFont": "Be Vietnam Pro, sans-serif",
                                "labelColor": "#525C6E",
                                "titleColor": "#525C6E",
                                "gridColor": "#EEF1F6",
                                "domainColor": "#E2E6EE",
                            },
                            "legend": {
                                "labelFont": "Be Vietnam Pro, sans-serif",
                                "labelColor": "#141923",
                            },
                        },
                        "encoding": {
                            "x": {
                                "field": "inv",
                                "type": "nominal",
                                "sort": sim_params["I"],
                                "axis": {"labelAngle": -45, "title": None},
                            },
                            "xOffset": {"field": "method"},
                            "y": {
                                "field": "shifts",
                                "type": "quantitative",
                                "stack": None,
                                "axis": {"tickMinStep": 1, "title": "Số ca trực"},
                            },
                            "color": {
                                "field": "method",
                                "type": "nominal",
                                "scale": {
                                    "domain": ["CP-SAT 2 pha", "Lịch gốc"],
                                    "range": ["#163A6B", "#CBD2DE"],
                                },
                                "legend": {"orient": "top", "title": None},
                            },
                            "tooltip": [
                                {"field": "inv", "type": "nominal", "title": "Giám thị"},
                                {"field": "method", "type": "nominal", "title": "Phương án"},
                                {"field": "shifts", "type": "quantitative", "title": "Số ca"},
                            ],
                        },
                    },
                    use_container_width=True,
                )
            with col_b2:
                df_summary_cmp = pd.DataFrame([
                    {
                        "Chỉ số": "Tải max",
                        "CP-SAT": live_sol["fairness"]["tai_lon_nhat"],
                        "Lịch gốc": base_metrics["tai_lon_nhat"],
                    },
                    {
                        "Chỉ số": "Tải min",
                        "CP-SAT": live_sol["fairness"]["tai_nho_nhat"],
                        "Lịch gốc": base_metrics["tai_nho_nhat"],
                    },
                    {
                        "Chỉ số": "Lệch L1 (q=1)",
                        "CP-SAT": live_sol["fairness"]["lech_L1_quanh_q"],
                        "Lịch gốc": base_metrics["lech_L1_quanh_q"],
                    },
                    {
                        "Chỉ số": "Vi phạm CS (S1)",
                        "CP-SAT": live_sol["soft"]["vi_pham_S1_loc"],
                        "Lịch gốc": base_metrics["vi_pham_S1_loc"],
                    },
                    {
                        "Chỉ số": "Vượt tải (S2)",
                        "CP-SAT": live_sol["soft"]["vi_pham_S2_load"],
                        "Lịch gốc": base_metrics["vi_pham_S2_load"],
                    },
                    {
                        "Chỉ số": "Mục tiêu Pha 2",
                        "CP-SAT": live_sol["objective"],
                        "Lịch gốc": base_metrics["phat_co_trong_so"],
                    },
                ])
                st.dataframe(df_summary_cmp, use_container_width=True, hide_index=True)

    # ---- Chẩn đoán Lõi Mâu thuẫn Tối tiểu (M1 MUS) ----
    with st.expander("Chi tiết lõi mâu thuẫn tối tiểu (M1 MUS — Minimal Unsatisfiable Subset)", expanded=False):
        if m1_mus:
            siet = m1_mus.get("phep_siet", {})
            mus_core = m1_mus.get("unsat_core", [])
            ho_rb = m1_mus.get("ho_rang_buoc", {})
            kc_tt = m1_mus.get("kiem_chung_toi_thieu", [])
            dat_tt = all(item.get("dat", False) for item in kc_tt) if kc_tt else False
            st.markdown(
                f"- **Phép siết bất khả thỏa (D3):** thu hẹp tập giám thị xuống ngưỡng `N* = {siet.get('nguong_N_sao', 14)}/{siet.get('tong_giam_thi', 18)}` người.\n"
                f"- **Kích thước lõi MUS:** `{len(mus_core)}` nhóm ràng buộc tối tiểu "
                f"(họ: `{', '.join(sorted(set(ho_rb.values())))}`).\n"
                f"- **Chứng minh tính tối thiểu (Deletion-based MUS):** `{'ĐẠT' if dat_tt else 'CHƯA ĐẠT'}` "
                f"({len(kc_tt)} phép thử — bỏ bất kỳ mệnh đề nào trong lõi đều trở lại `SAT`)."
            )
            if mus_core:
                df_mus = pd.DataFrame([
                    {"Nhóm ràng buộc trong MUS": g, "Họ ràng buộc": ho_rb.get(g, "—")}
                    for g in mus_core
                ])
                st.dataframe(df_mus, use_container_width=True, hide_index=True)
            if kc_tt:
                st.caption("Kết quả kiểm chứng xóa từng phần tử khỏi MUS:")
                st.dataframe(pd.DataFrame(kc_tt), use_container_width=True, hide_index=True)
        else:
            st.info("Chế độ dữ liệu tải lên hoặc chưa có `m1_logic/out/unsat_core.json`.")
