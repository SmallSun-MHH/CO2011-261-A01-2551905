# Kịch Bản Video Thuyết Trình ~30 Phút & Cẩm Nang Live App Change (Module 5 — `rv.video`, 6.0 điểm)

> **Yêu cầu Rubric (`rubric.yaml`):** *"~30-min video; each member presents own module and makes one change to the app against a spec revealed at recording time."*
> **Quy tắc bắt buộc:** Cả **5/5 thành viên** đều bật camera, tự trình bày phần mình làm, và **mỗi người thực hiện 1 thay đổi trực tiếp** trên ứng dụng `streamlit run app/app.py` (mở code → sửa → lưu → bấm `Rerun` trên trình duyệt cho thấy hiệu lực ngay).

---

## 1. Phân bổ Thời lượng 30 Phút (5 thành viên × ~6 phút)

| Khung giờ | Thành viên | Slide | Nội dung trình bày + Demo trên màn hình |
|---|---|---|---|
| **00:00 – 06:00** | **2551909 Trần Bùi Bảo Long** | Slide 1, 2, 3, 6 | Giới thiệu bài toán IAP, dữ liệu 73×27 ngày, đặc tả FOL H1–H5 & S1–S2 (`m1_logic/spec.md`), tiền xử lý D8 (`m2_ilp/preprocess.py`) và chứng minh Bổ đề bơm 3 bước $L = \{\#M = \#A\}$ (`pumping_proof.md`). |
| **06:00 – 12:00** | **2551920 Nguyễn Quang Phúc** | Slide 3, 4, 5 | Cầu nối Logic $\to$ LP (`bang_logic_to_lp.py`), đối chứng độc lập PuLP 60/60 & 4 phản ví dụ LP-relaxation (`crosscheck_pulp.py`, `counterexample_lp_relax.py`), quy đổi chuỗi thực tế `majority` và hiệu chỉnh $k=4, c=5$ (`strings_from_data.py`). |
| **12:00 – 18:00** | **2551918 Nguyễn Phong Phú** | Slide 4, 5, 8, 10 | Mô hình CP-SAT từ điển 2 pha + sửa lỗi `AddAbsEquality` (D10), tích 4 DFA + Hopcroft 155 trạng thái + `AddAutomaton` D15 (`t*=7, L1=34`), và rà soát trung thực M4 (`identify.py`, `fairness_ablation.py`, vá `app/__init__.py`). |
| **18:00 – 24:00** | **2551907 Trần Tuấn Kiệt** | Slide 3, 5, 7, 11 | Mã hóa CNF `seqcounter`, ràng buộc mềm S1/S2 (`soft.py`), 4 DFA R1–R4, chọn tham số `calibrate.py` ($a, b, r, F^* = 7/6$), và demo **Tab 2** kiểm tra chuỗi ca trực trên DFA 155 trạng thái (`app/views/temporal.py` hoặc fallback). |
| **24:00 – 30:00** | **2551905 Trần Anh Khôi** | Slide 7, 9, 11, 12 | Cắt lát `slice_builder.py`, bảng nhân chứng Myhill–Nerode 11.935 cặp, hệ động lực vòng đóng M4-A (Lyapunov, cú sốc nghỉ ốm `CB003/CB005`, Xích Markov), demo **Tab 1 (What-If + CSV upload) & Tab 3**, chạy `tools/check_m5.py` tổng kết. |

---

## 2. Cẩm Nang "Live App Change" (Các vị trí code cần nhớ để sửa trong < 60 giây)

Khi giảng viên công bố yêu cầu thay đổi nhỏ lúc quay video, cả 5 thành viên tra đúng file & hàm dưới đây để sửa nhanh, không lúng túng:

| Dạng yêu cầu live change có thể gặp | File cần mở | Vị trí sửa nhanh |
|---|---|---|
| **1. Thêm / đổi chỉ số KPI, tiêu đề hoặc cảnh báo trên trang chính** | `app/app.py` | Hàm `main()` — khối thanh 4 cờ `b1, b2, b3, b4 = st.columns(4)` (dòng ~300–330) hoặc `with st.sidebar:`. |
| **2. Thêm bộ lọc / nút tải CSV lịch phân công ở Tab 1** | `app/views/plan.py` | Sau dòng `st.dataframe(df_assign, ...)` — thêm 1 dòng `st.download_button("Tải lịch CSV", df_assign.to_csv(index=False).encode("utf-8-sig"), "schedule.csv", "text/csv")`. |
| **3. Cho phép chỉnh trực tiếp trọng số mềm (`w_loc`, `w_load`, `w_fair`)** | `app/views/plan.py` | Trong `_solve_scenario_cached(...)`: truyền thêm `weights_override` hoặc sửa `sim_params["weights"]` trước khi gọi `solve_week(sim_params, ...)`. |
| **4. Đổi chuỗi mẫu hoặc thêm quy tắc kiểm tra / bộ lọc giám thị vi phạm ở Tab 2** | `app/app.py` (hoặc `app/views/temporal.py`) | Trong `_render_temporal_fallback()` — sửa `default_w` hoặc thêm `st.checkbox("Chỉ hiện giám thị REJECT")` lọc `scan_rows`. |
| **5. Đổi kịch bản cú sốc hoặc giới hạn thanh trượt $(\gamma, N)$ ở Tab 3** | `app/views/dynamics.py` | Phân mục `sub_tabs[4]` — sửa `st.slider("Chọn hệ số phản hồi γ:", ...)` hoặc thêm nút gọi `run_perturbation_experiment(...)` với danh sách giám thị sốc tùy chọn. |
| **6. Kiểm chứng sau khi sửa không làm hỏng app** | Terminal | Chạy `.\.venv\Scripts\python.exe tools/check_m5.py` để chứng minh 0 ngoại lệ ngay trên video. |

---

## 3. Checklist Chuẩn Bị Trước Khi Bấm Quay
1. Mở sẵn 2 cửa sổ: **VS Code** (repo `CO2011-261-A01-2551905`, kích hoạt `.venv`) và **Trình duyệt** (`http://localhost:8501` đang chạy `streamlit run app/app.py` + tab `report/slides.pdf`).
2. Chạy trước `python run_all.py --seed 43003334` để toàn bộ JSON/PNG mới nhất đã sẵn sàng (Streamlit load `< 2s`).
3. Kiểm tra âm thanh mic cả 5 người, chia sẻ màn hình độ phân giải 1080p, chữ terminal/code zoom `125%` dễ đọc.
4. Giữ tổng thời lượng **27–32 phút** (mỗi người ~5.5–6 phút), không cắt ghép phần thực hiện Live App Change.
