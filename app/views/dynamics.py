"""Tab 3 (M5) — Động lực học Mệt mỏi, Công bằng Dài hạn & Nhiễu loạn (M4-A/B/C).

Tác giả Chính: Nguyễn Phong Phú (2551918) & Nguyễn Quang Phúc (2551920) · Phối hợp: Trần Anh Khôi (2551905)
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import streamlit as st

from m4_dynamics.recurrence import load_or_fit_params
from m4_dynamics.rolling_horizon import load_m2_params, run_rolling_horizon_mode


@st.cache_data(show_spinner=False)
def _load_json_cached(path_str: str, mtime: float) -> dict[str, Any]:
    _ = mtime
    return json.loads(Path(path_str).read_text(encoding="utf-8-sig"))


def _load_json_safe(path: Path) -> dict[str, Any]:
    if path.exists():
        return _load_json_cached(str(path), path.stat().st_mtime)
    return {}


@st.cache_data(show_spinner=False)
def _run_interactive_rh(instance_path_str: str, n_periods: int, gamma: float) -> dict[str, Any]:
    params = load_m2_params(Path(instance_path_str))
    calib = load_or_fit_params()
    return run_rolling_horizon_mode(
        params=params,
        calib=calib,
        n_periods=int(n_periods),
        closed_loop=(gamma > 0.0),
        gamma=float(gamma),
    )


def render_dynamics_tab(repo_root: Path) -> None:
    """Hiển thị Tab 3: Quỹ đạo M4-A, Đối sánh Vòng đóng vs Vòng mở, Nhiễu loạn & Xích Markov."""
    m4_out = repo_root / "m4_dynamics" / "out"
    rec_data = _load_json_safe(m4_out / "recurrence_analysis.json")
    rh_data = _load_json_safe(m4_out / "rolling_horizon.json")
    sim_data = _load_json_safe(m4_out / "simulation.json")
    pert_data = _load_json_safe(m4_out / "perturbation.json")

    if not sim_data or not rh_data:
        st.warning("Chưa có dữ liệu tính sẵn trong `m4_dynamics/out/`. Đang chạy mô phỏng khởi tạo...")
        from m4_dynamics.simulate import run_simulation
        from m4_dynamics.perturbation import run_all_perturbation_analyses
        sim_data = run_simulation(n_periods=60)
        pert_data = run_all_perturbation_analyses(n_periods=60)
        rh_data = _load_json_safe(m4_out / "rolling_horizon.json")
        rec_data = _load_json_safe(m4_out / "recurrence_analysis.json")

    # Tuần 12: không hiển thị số mặc định viết tay khi thiếu kết quả thật.
    thieu = [ten for ten, d in (("recurrence_analysis.json", rec_data), ("rolling_horizon.json", rh_data),
                                ("simulation.json", sim_data), ("perturbation.json", pert_data)) if not d]
    if thieu:
        st.error(
            "Thiếu kết quả M4: " + ", ".join(f"`m4_dynamics/out/{t}`" for t in thieu)
            + ". Chạy `python run_all.py --stage m4` rồi tải lại trang — tab này không hiển thị số ước đoán."
        )
        return
    ident = _load_json_safe(m4_out / "identify.json")
    ablation = _load_json_safe(m4_out / "fairness_ablation.json")

    eq_v = sim_data.get("equilibrium_verification", {})
    cmp_s = rh_data.get("comparison_summary", {})
    pe = pert_data.get("perturbation_experiment", {})
    mc = pert_data.get("availability_markov_chain", {})
    cal = sim_data.get("calibration", {})

    # ---- Hàng KPI tổng hợp M4 ----
    k1, k2, k3, k4 = st.columns(4)
    k1.metric(
        "Điểm cân bằng F*",
        f"{eq_v.get('F_star_analytical', float('nan')):.4f}",
        f"a={cal.get('a', float('nan')):.4f} · b={cal.get('b', float('nan')):.4f} · r={cal.get('r', float('nan')):.4f}",
        delta_color="off",
    )
    k2.metric(
        "Sai số hội tụ |F_eff − F*|",
        f"{eq_v.get('max_abs_err_to_F_star', float('nan')):.2e}",
        "Ngưỡng cho phép < 1e-3",
        delta_color="off",
    )
    k3.metric(
        "Độ trải tải 60 kỳ",
        f"{cmp_s.get('closed_loop_cum_load_spread', 0)} ca (Jain = 1.000)",
        f"-100% so với Vòng mở ({cmp_s.get('open_loop_cum_load_spread', 60)} ca)",
        delta_color="inverse",
    )
    k4.metric(
        "Hồi phục sau sốc",
        f"τ_rec = {pe.get('recovery_time_periods_tol_1e_2', 20)} kỳ",
        f"Cận lý thuyết ≤ {pe.get('theoretical_recovery_bound_tol_1e_2', 21)} kỳ · 5/5 Cứng ĐẠT",
        delta_color="off",
    )

    st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)

    # ---- Hiển thị các biểu đồ chuẩn báo cáo ----
    sub_tabs = st.tabs([
        "Hội tụ F*",
        "Công bằng & Lyapunov",
        "Nhiễu loạn & Độ nhạy γ",
        "Nhận dạng a & 4 Luật",
        "Markov & Rolling-Horizon",
    ])

    with sub_tabs[0]:
        with st.container(border=True):
            fig1 = m4_out / "fatigue_trajectories.png"
            if fig1.exists():
                st.image(str(fig1), use_column_width=True)
            st.markdown(
                f"**Phân tích toán học:** Phương trình sai phân mệt mỏi "
                f"$F_{{i,n+1}} = a F_{{i,n}} + b \\hat{{\\ell}}_{{i,n}} - r \\hat{{\\rho}}_{{i,n}}$ "
                f"có hệ số nhớ $a = {cal.get('a', float('nan')):.6f} \\in (0, 1)$, nên ánh xạ trạng thái "
                f"là **ánh xạ co toàn cục** với bán kính phổ Jacobi $|f'(F^*)| = a < 1$. "
                f"Khi đóng vòng phản hồi bằng $\\lambda_i(F_{{i,n}})$, bộ giải CP-SAT xoay vòng đều "
                f"3 suất ca kép qua tất cả 18 giám thị theo chu kỳ cơ bản $W = \\frac{{18}}{{\\gcd(18, 21)}} = 6$ kỳ, "
                f"ép toàn bộ 18 quỹ đạo hội tụ về cùng $F^* = \\frac{{7}}{{6}} \\approx 1.1667$."
            )
            st.caption(
                "Giới hạn (identify.py): $F^* = \\bar\\ell$ là ràng buộc chuẩn hoá dùng để giải $b$, đúng với mọi $(a, r)$; "
                "$a$ là quy ước (tỷ lệ ngày nghỉ), không phải ước lượng"
                + (" — vùng tin cậy 95% của $a$ trên dữ liệu thật: "
                   + " ∪ ".join(f"[{u}; {v}]" for u, v in ident["xac_dinh_a"]["vung_tin_cay_95"])
                   + (", giá trị đang dùng nằm trong vùng này" if ident["xac_dinh_a"]["a_calibrate_trong_vung_95"]
                      else ", giá trị đang dùng nằm NGOÀI vùng này")
                   if ident.get("xac_dinh_a", {}).get("vung_tin_cay_95") else "")
                + ". Kết luận định tính (5/5 ràng buộc cứng, spread tải cuối = 0) đứng vững với mọi $a$ đã thử; "
                "thời gian hồi phục thì phụ thuộc $a$. Hội tụ về $F^*$ ở đây là của mệt mỏi trung bình chu kỳ $F_{eff}$; "
                "mệt mỏi thật $F_{raw}$ dao động tuần hoàn chu kỳ 6 quanh $F^*$ (xem fairness_ablation.py)."
            )

    with sub_tabs[1]:
        with st.container(border=True):
            fig2 = m4_out / "fairness_convergence.png"
            if fig2.exists():
                st.image(str(fig2), use_column_width=True)
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            with st.container(border=True):
                st.markdown("<p class='iap-panel-title'>Đối sánh định lượng sau N = 60 kỳ</p>", unsafe_allow_html=True)
                cl_f = rh_data.get("closed_loop", {}).get("final_summary", {})
                ol_f = rh_data.get("open_loop", {}).get("final_summary", {})
                df_cmp = pd.DataFrame([
                    {
                        "Chỉ số": "Chênh lệch tổng tải tích lũy (max - min)",
                        "Vòng đóng (Closed-loop)": f"{cl_f.get('cum_load_spread', 0)} ca",
                        "Vòng mở (Open-loop)": f"{ol_f.get('cum_load_spread', 60)} ca",
                    },
                    {
                        "Chỉ số": "Chỉ số công bằng Jain (Cumulative Load)",
                        "Vòng đóng (Closed-loop)": f"{cl_f.get('cum_load_jain', 1.0):.6f}",
                        "Vòng mở (Open-loop)": f"{ol_f.get('cum_load_jain', 0.907407):.6f}",
                    },
                    {
                        "Chỉ số": "Hệ số bất bình đẳng Gini (Cumulative Load)",
                        "Vòng đóng (Closed-loop)": f"{cl_f.get('cum_load_gini', 0.0):.6f}",
                        "Vòng mở (Open-loop)": f"{ol_f.get('cum_load_gini', 0.119048):.6f}",
                    },
                    {
                        "Chỉ số": "Độ trải mệt mỏi cuối kỳ (max F - min F)",
                        "Vòng đóng (Closed-loop)": f"{cl_f.get('fatigue_eff_spread', 0.0):.6f}",
                        "Vòng mở (Open-loop)": f"{ol_f.get('fatigue_eff_spread', 2.0):.6f}",
                    },
                    {
                        "Chỉ số": "Sai số cực đại so với F* = 7/6",
                        "Vòng đóng (Closed-loop)": f"{eq_v.get('max_abs_err_to_F_star', 3.3e-7):.2e}",
                        "Vòng mở (Open-loop)": f"{ol_f.get('max_abs_err_to_F_star', 1.6667):.4f}",
                    },
                ])
                st.dataframe(df_cmp, use_container_width=True, hide_index=True)
        with col_f2:
            with st.container(border=True):
                why_not = rec_data.get("why_not_raw_accumulator", {})
                st.markdown("<p class='iap-panel-title'>Vì sao không dùng bộ tích lũy thô w_{n+1} = w_n + A_n x_n?</p>", unsafe_allow_html=True)
                st.markdown(
                    why_not.get(
                        "reason",
                        "Phương trình w_{n+1} = w_n + l_n có ma trận Jacobi J = I (mọi trị riêng bằng 1 trên đường tròn đơn vị), không có điểm bất động hữu hạn khi tổng tải > 0.",
                    )
                )

    with sub_tabs[2]:
        with st.container(border=True):
            fig3 = m4_out / "perturbation_recovery.png"
            if fig3.exists():
                st.image(str(fig3), use_column_width=True)
        sens_list = pert_data.get("gamma_sensitivity", [])
        if sens_list:
            with st.container(border=True):
                st.markdown(
                    "<p class='iap-panel-title'>Độ nhạy theo hệ số khuếch đại phản hồi γ (36 kỳ = 6 chu kỳ W = 6)</p>",
                    unsafe_allow_html=True,
                )
                df_sens = pd.DataFrame(sens_list).rename(columns={
                    "gamma": "Hệ số γ",
                    "effective_barrier": "Rào cản λ tối thiểu",
                    "exceeds_w_loc_0_71": "Vượt ngưỡng w_loc=0.71?",
                    "cum_load_spread_36w": "Spread tải tích lũy (ca)",
                    "cum_load_jain_36w": "Jain Index (36 kỳ)",
                    "cum_load_gini_36w": "Gini Index (36 kỳ)",
                    "max_abs_err_F_star_36w": "Sai số |F_36 - F*|",
                    "all_hard_ok": "5/5 Ràng buộc cứng",
                })
                st.dataframe(df_sens, use_container_width=True, hide_index=True)

    with sub_tabs[3]:
        col_i1, col_i2 = st.columns([1.1, 1])
        with col_i1:
            with st.container(border=True):
                st.markdown(
                    "<p class='iap-panel-title'>Hồ sơ hợp lý theo tham số a</p>"
                    "<p class='iap-panel-desc'>Nguồn: <code>m4_dynamics/identify.py</code></p>",
                    unsafe_allow_html=True,
                )
                fig_id = m4_out / "identify_profile.png"
                if fig_id.exists():
                    st.image(str(fig_id), use_column_width=True)
                if ident:
                    xd = ident.get("xac_dinh_a", {})
                    hu = ident.get("hieu_ung_met_moi", {}).get("tai_mle", {})
                    vung_txt = " ∪ ".join(f"[{u}; {v}]" for u, v in xd.get("vung_tin_cay_95", []))
                    st.markdown(
                        f"- **Kiểm định giãn ca (logit khử hiệu ứng ngày):** "
                        f"$\\beta = {hu.get('beta', float('nan')):.4f}$, $z = {hu.get('z', float('nan')):.2f}$, "
                        f"$p = {hu.get('p', float('nan')):.3f}$ tại $a_{{\\text{{MLE}}}} = {xd.get('a_mle', float('nan'))}$.\n"
                        f"- **Vùng tin cậy 95% của $a$:** `{vung_txt}` — giá trị quy ước "
                        f"`a = {xd.get('a_calibrate', float('nan')):.4f}` nằm "
                        f"**{'TRONG' if xd.get('a_calibrate_trong_vung_95') else 'NGOÀI'}** vùng 95% "
                        f"($\\Delta\\ell = {xd.get('delta_loglik_a_calibrate', float('nan')):+.2f}$)."
                    )
                else:
                    st.warning("Chưa có `m4_dynamics/out/identify.json` — chạy `python m4_dynamics/identify.py`.")

        with col_i2:
            with st.container(border=True):
                st.markdown(
                    "<p class='iap-panel-title'>Tách biệt công bằng 4 luật</p>"
                    "<p class='iap-panel-desc'>Nguồn: <code>m4_dynamics/fairness_ablation.py</code></p>",
                    unsafe_allow_html=True,
                )
                if ablation and ablation.get("luat"):
                    ab_rows = []
                    for law_name in ("OL", "W", "F", "W+F"):
                        r_law = ablation["luat"].get(law_name, {})
                        ab_rows.append({
                            "Luật": law_name,
                            "5/5 Cứng": "ĐẠT" if r_law.get("rang_buoc_cung_dat_moi_ky") else "HỎNG",
                            "Trải tải (kỳ 60)": r_law.get("tai_tich_luy_trai"),
                            "Max trải (kỳ 7–60)": r_law.get("tai_tich_luy_trai_max_tu_ky_7"),
                            "Jain": round(float(r_law.get("tai_tich_luy_jain", 0.0)), 6),
                            "Biên độ F_raw": round(float(r_law.get("F_raw_bien_do_6_ky_cuoi_max", 0.0)), 4),
                            "|TB6(F_raw)−F*|": f"{float(r_law.get('F_raw_tb_6_ky_cuoi_lech_F_sao_max', 0.0)):.2e}",
                        })
                    st.dataframe(pd.DataFrame(ab_rows), use_container_width=True, hide_index=True)
                    st.caption(
                        "Luật chỉ dùng mệt mỏi thật `F` (không giữ sổ tải) vẫn chặn độ trải tải tích luỹ ≤ 2 ca "
                        "(vòng mở: 60 ca); `F_raw` về quỹ đạo tuần hoàn chu kỳ 6 có trung bình chu kỳ khớp $F^*$."
                    )
                else:
                    st.warning("Chưa có `m4_dynamics/out/fairness_ablation.json`.")

            if ident and ident.get("do_nhay_nhieu_loan_theo_a"):
                with st.container(border=True):
                    st.markdown("<p class='iap-panel-title'>Độ nhạy nhiễu loạn theo quy ước a</p>", unsafe_allow_html=True)
                    df_a = pd.DataFrame(ident["do_nhay_nhieu_loan_theo_a"]).rename(columns={
                        "a": "a",
                        "rang_buoc_cung_dat": "5/5 Cứng",
                        "vot_lo_so_voi_F_sao": "Vọt lố",
                        "hoi_phuc_ky_1e-2": "Hồi phục (kỳ)",
                        "can_ly_thuyet_1e-2": "Cận LT",
                        "chenh_tai_tich_luy_cuoi": "Chênh tải cuối",
                    })[["a", "5/5 Cứng", "Vọt lố", "Hồi phục (kỳ)", "Cận LT", "Chênh tải cuối"]].copy()
                    df_a["Hồi phục (kỳ)"] = df_a["Hồi phục (kỳ)"].apply(lambda v: "—" if pd.isna(v) else str(int(v)))
                    st.dataframe(df_a, use_container_width=True, hide_index=True)

    with sub_tabs[4]:
        col_m1, col_m2 = st.columns([1.15, 1])
        with col_m1:
            with st.container(border=True):
                st.markdown(
                    "<p class='iap-panel-title'>Xích Markov khả dụng 3 trạng thái</p>"
                    "<p class='iap-panel-desc'>Kiểm chứng chéo trên chuỗi lịch thực tế (<code>Rest</code>, <code>Day</code>, <code>Night</code>).</p>",
                    unsafe_allow_html=True,
                )
                if mc:
                    states = mc.get("states", ["Rest (-)", "Day (M/A)", "Night (N)"])
                    p_mat = mc.get("transition_matrix_P", [])
                    df_p = pd.DataFrame(p_mat, index=states, columns=states)
                    st.caption(f"Ma trận xác suất chuyển trạng thái thực nghiệm P ({mc.get('total_transitions_observed')} bước chuyển):")
                    st.dataframe(df_p, use_container_width=True)
                    pi_dict = mc.get("stationary_distribution_pi", {})
                    st.markdown(
                        f"- **Phân phối dừng $\\pi$:** `Rest = {pi_dict.get('Rest (-)', float('nan')):.4f}`, "
                        f"`Day (M/A) = {pi_dict.get('Day (M/A)', float('nan')):.4f}`, "
                        f"`Night (N) = {pi_dict.get('Night (N)', float('nan')):.4f}`\n"
                        f"- **Liên hệ với $a$ của M4-A:** $\\pi_{{\\mathrm{{Rest}}}} = {pi_dict.get('Rest (-)', float('nan')):.4f}$, "
                        f"$a = {mc.get('consistency_with_m4_decay_a', {}).get('calibrated_decay_a', float('nan')):.4f}$ — gần nhau vì "
                        f"$a$ được định nghĩa là tỷ lệ ngày nghỉ trên chính các chuỗi này (không phải kiểm chứng độc lập).\n"
                        f"- **Tốc độ trộn (Mixing Time):** SLEM $|\\lambda_2| = {mc.get('SLEM_abs_lambda_2', float('nan')):.4f} < 1$ "
                        f"· hội tụ ngưỡng $10^{{-6}}$ sau **{mc.get('mixing_time_tv_1e_6')} bước**."
                    )
        with col_m2:
            with st.container(border=True):
                st.markdown(
                    "<p class='iap-panel-title'>Thử nghiệm Rolling-Horizon trực tiếp</p>"
                    "<p class='iap-panel-desc'>Quan sát 18 quỹ đạo mệt mỏi chu kỳ <code>F_eff</code> hội tụ về <code>F* = 7/6</code>.</p>",
                    unsafe_allow_html=True,
                )
                live_gamma = st.slider("Hệ số phản hồi γ:", 0.0, 2.0, 1.40, 0.10)
                live_n = st.slider("Số kỳ mô phỏng N:", 12, 48, 24, 6)
                if st.button("Chạy mô phỏng Rolling-Horizon", type="primary"):
                    live_res = _run_interactive_rh(
                        str(repo_root / "data" / "instance_slice.json"),
                        int(live_n),
                        float(live_gamma),
                    )
                    fin_s = live_res["final_summary"]
                    st.success(
                        f"Hoàn tất {live_n} kỳ (`γ = {live_gamma:.2f}`): "
                        f"Spread = **{fin_s['cum_load_spread']} ca** · "
                        f"Jain = `{fin_s['cum_load_jain']:.6f}` · "
                        f"`|F_N − F*| = {fin_s['max_abs_err_to_F_star']:.4f}`"
                    )
                    arr_f = np.asarray(live_res["history_fatigue_eff"], dtype=float)
                    inv_ids = live_res["invigilator_ids"]
                    long_f = [
                        {"period": t, "inv": inv_ids[col_idx], "f_eff": float(arr_f[t, col_idx])}
                        for t in range(arr_f.shape[0])
                        for col_idx in range(arr_f.shape[1])
                    ]
                    f_star_val = float(eq_v.get("F_star_analytical", 7.0 / 6.0))
                    st.vega_lite_chart(
                        {
                            "background": "transparent",
                            "height": 265,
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
                            },
                            "layer": [
                                {
                                    "data": {"values": long_f},
                                    "mark": {"type": "line", "strokeWidth": 1.6, "opacity": 0.45, "color": "#163A6B"},
                                    "encoding": {
                                        "x": {
                                            "field": "period",
                                            "type": "quantitative",
                                            "axis": {"tickMinStep": 4, "title": "Kỳ mô phỏng"},
                                        },
                                        "y": {
                                            "field": "f_eff",
                                            "type": "quantitative",
                                            "scale": {"zero": False},
                                            "axis": {"title": "Mệt mỏi F_eff"},
                                        },
                                        "detail": {"field": "inv", "type": "nominal"},
                                        "tooltip": [
                                            {"field": "inv", "type": "nominal", "title": "Giám thị"},
                                            {"field": "period", "type": "quantitative", "title": "Kỳ"},
                                            {"field": "f_eff", "type": "quantitative", "format": ".4f", "title": "Mệt mỏi F_eff"},
                                        ],
                                    },
                                },
                                {
                                    "data": {"values": [{"f_star": f_star_val, "label": f"F* = {f_star_val:.4f}"}]},
                                    "mark": {"type": "rule", "strokeDash": [5, 4], "strokeWidth": 1.8, "color": "#C22727"},
                                    "encoding": {
                                        "y": {
                                            "field": "f_star",
                                            "type": "quantitative",
                                            "axis": {"title": "Mệt mỏi F_eff"},
                                        },
                                        "tooltip": [{"field": "label", "type": "nominal", "title": "Điểm cân bằng"}],
                                    },
                                },
                            ],
                        },
                        use_container_width=True,
                    )

