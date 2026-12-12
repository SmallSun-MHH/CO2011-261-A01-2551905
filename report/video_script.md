# Kịch Bản Video Thuyết Trình ~30 Phút & Thực Hành Tương Tác Web (Module 5 — `rv.video`)

- **Mã nhóm / Tiêu đề video bắt buộc:** `CO2011-261-A01-2551905`
- **Seed định danh:** `43003334` · **Trọng số mềm:** `w_loc = 0.71`, `w_load = 1.62`, `w_fair = 1.33`
- **Web App Cloud (trực tuyến):** [https://co2011-iap-2551905.streamlit.app/](https://co2011-iap-2551905.streamlit.app/)
- **Web App Local (dùng để sửa code & bấm `Rerun` Live Change):** `http://localhost:8501` (`.\.venv\Scripts\streamlit.exe run app/app.py`)
- **Yêu cầu Rubric (`rv.video` — 6.0 điểm + `individual_factor` [0.5, 1.1]):**
  > *"~30-min video; each member presents own module and makes one change to the app against a spec revealed at recording time."*

---

## 1. Quy Tắc Quay Video & Bố Trí Màn Hình Chuẩn

1. **Bật camera cho cả 5/5 thành viên** xuyên suốt buổi quay (hoặc người đang nói bật cam + chia sẻ màn hình; tốt nhất là chia sẻ màn hình 1080p có khung webcam cả nhóm ở góc phải trên).
2. **Đặt tiêu đề video và slide bìa chứa chính xác mã nhóm `CO2011-261-A01-2551905`**.
3. **Mỗi thành viên giữ thời lượng ~5.5–6.0 phút** (tổng video **28–31 phút**) và **tự tay thực hiện đủ 3 phần**:
   - **Phần A (1.5–2.0 phút):** Trình bày toán học + kiến trúc module mình phụ trách (slide + code chính trong repo).
   - **Phần B (2.0–2.5 phút):** Thao tác tương tác trực tiếp trên **Web App** (bấm nút, chọn multiselect, kéo slider, bật toggle, tải CSV, đối chiếu số liệu trên từng tab/sub-tab).
   - **Phần C (1.5 phút):** Thực hiện **1 Live App Change** trực tiếp trên `http://localhost:8501` (mở VS Code $\to$ sửa file $\to$ nhấn `Ctrl+S` $\to$ bấm **`Rerun` / `Always rerun`** trên Chrome thấy kết quả đổi ngay, **không cắt ghép**).
4. **Mở sẵn 3 cửa sổ trên màn hình trước khi bấm `Record`:**
   - **Cửa sổ 1 (Trình duyệt):** Tab 1 mở `http://localhost:8501` (local để demo & `Rerun`), Tab 2 mở `https://co2011-iap-2551905.streamlit.app/` (bản Cloud), Tab 3 mở [slides.pdf](report/slides.pdf).
   - **Cửa sổ 2 (VS Code):** Mở sẵn 3 tệp chính của Web App là `app/app.py`, `app/views/plan.py`, `app/views/dynamics.py` (cộng thêm thư mục module riêng của từng người).
   - **Cửa sổ 3 (Terminal):** Đứng tại gốc repo `CO2011-261-A01-2551905`, kích hoạt `.venv`, phóng chữ `125%`.

---

## 2. Phân Công 5 Thành Viên ↔ 5 Module (Tổng 30 Phút)

| Khung giờ | Thành viên (MSSV) | Module phụ trách chính | Khu vực thao tác chính trên Web | Tệp sửa khi Live App Change | Đóng góp chéo cần nhắc ngắn |
|---|---|---|---|---|---|
| **00:00 – 06:00** | **Trần Bùi Bảo Long** (`2551909`) | **Module 1: Logic (FOL, SAT & MUS)** | Header, Sidebar Ledger, thẻ `M1 Logic`, **Tab 1** (What-If vô nghiệm `N* = 14/18` + Expander MUS) | `app/views/plan.py` (dòng `367`) hoặc `app/app.py` | `m1_logic/spec.md`, `m2_ilp/preprocess.py` (D8), `m3_automata/pumping_proof.md` |
| **06:00 – 12:00** | **Nguyễn Quang Phúc** (`2551920`) | **Module 2: Quy hoạch nguyên ILP (CP-SAT & PuLP)** | Thẻ `M2 ILP`, **Tab 1** (KPI Pha 2 `3.99`, Slider `MaxLoad`, Ma trận `18×6`, `Tải xuống CSV`, Vega-Lite cột nhóm vs Baseline) | `app/views/plan.py` (dòng `61–75`, `166–188`) | `m1_logic/bang_logic_to_lp.py`, `m2_ilp/crosscheck_pulp.py`, `counterexample_lp_relax.py`, `m3_automata/strings_from_data.py` |
| **12:00 – 18:00** | **Trần Tuấn Kiệt** (`2551907`) | **Module 3: Otomat hữu hạn & `AddAutomaton`** | Thẻ `M3 Temporal`, **Tab 2** (5 nút nạp mẫu `Hợp lệ`/`Lỗi R1–R4`, bảng vết DFA `155` trạng thái, công tắc `Chỉ xem vi phạm` trên 73 giám thị) | `app/app.py` (dòng `512–600`) hoặc `app/views/temporal.py` | `m1_logic/cnf_encoder.py`, `m2_ilp/soft.py`, `m3_automata/dfa_r1..r4.json`, `m4_dynamics/calibrate.py` |
| **18:00 – 24:00** | **Nguyễn Phong Phú** (`2551918`) | **Module 4: Hệ động lực Mệt mỏi & Công bằng** | Thẻ `M4 Dynamics`, **Tab 3** (cả 5 sub-tab: Hội tụ `F*`, Lyapunov, Sốc `CB003/CB005`, `identify_profile` + 4 luật công bằng, Markov & mô phỏng `γ` trực tiếp) | `app/views/dynamics.py` (dòng `322–395`) | `m1_logic/unsat_core.py`, `m2_ilp/model.py`, `m3_automata/product_minimize.py`, `regular_to_ilp.py`, `m4_dynamics/identify.py`, `fairness_ablation.py` |
| **24:00 – 30:00** | **Trần Anh Khôi** (`2551905`) | **Module 5: Tích hợp Web App & Đóng gói** | Toàn trang **Cloud URL**, Sidebar upload CSV `data/dataset.csv` trong bộ nhớ (`disk_write=False`), Tab 1–3 tổng hợp & `tools/check_m5.py` | `app/views/plan.py` (dòng `240–256`) hoặc `app/app.py` (dòng `765–809`) | `m1_logic/slice_builder.py`, Myhill–Nerode (`11,935` cặp), `m4_dynamics/{recurrence,rolling_horizon,simulate,perturbation}.py`, `tools/check_m4.py`, `tools/check_m5.py` |

---

## 3. Phân Đoạn 1 (00:00 – 06:00): Trần Bùi Bảo Long (`2551909`) — Module 1 (Logic, SAT & MUS)

- **Vai trò:** Giới thiệu toàn bài toán phân công giám thị (IAP) của Khoa, trình bày đặc tả Logic bậc nhất (`m1_logic/spec.md`), thực hành chẩn đoán SAT / UNSAT / Lõi mâu thuẫn tối tiểu (MUS) trực tiếp trên **Tab 1** của Web App.
- **Chuẩn bị trước khi nói:** Mở sẵn tab Chrome tại `http://localhost:8501` (Tab 1 đang mở) và Tab `slides.pdf` ở Slide 1, 2, 3, 6.

### 3.1. Bảng Hành Động Web ↔ Lời Thuyết Minh Chi Tiết

| Mốc giờ | Hành động trực tiếp trên Web / Màn hình | Lời thuyết minh chuẩn (nói tự nhiên, rõ ý) |
|---|---|---|
| **00:00 – 00:45** | Mở `https://co2011-iap-2551905.streamlit.app/` (hoặc `localhost:8501`). Rê chuột chỉ lần lượt **Header**, **Sidebar (`.iap-ledger`)** và **4 thẻ trạng thái trên đỉnh trang**. | *"Chào thầy/cô và các bạn, chúng em là nhóm **CO2011-261-A01-2551905** gồm 5 thành viên: Long, Phúc, Kiệt, Phú và Khôi. Hôm nay nhóm trình bày hệ thống **Phân công Giám thị (Invigilator Assignment Problem)** sử dụng dữ liệu lịch thi thực tế của Khoa với seed cố định `43003334` và bộ trọng số mềm `[0.71, 1.62, 1.33]`. Trước mặt thầy/cô là ứng dụng web Streamlit nhóm đã triển khai trực tuyến theo phong cách Modern Swiss Workbench, tích hợp khép kín cả 4 module: từ Logic M1, Quy hoạch nguyên M2, Otomat M3 đến Hệ động lực M4. Em là **Trần Bùi Bảo Long (2551909)**, phụ trách trình bày **Module 1 — Logic vị từ, SAT và MUS**."* |
| **00:45 – 02:15** | Chuyển nhanh sang `slides.pdf` Slide 2–3 (hoặc mở `m1_logic/spec.md` trong VS Code), chỉ 5 vị từ và 5 ràng buộc cứng `H1–H5`. | *"Bài toán IAP toàn kỳ gồm `73` giám thị trên `27` ngày (`472` ngày-người có ca thi). Cho Module 1 & 2, hệ thống cắt lát ngày cao điểm **28/05/2026** gồm `|I| = 18` giám thị và `|J| = 6` ca thi với tổng nhu cầu `21` lượt gán (đáng chú ý là khung `13g00` có 2 ca trùng giờ: `20260528_3@Cơ sở 1` cần `1` người và `20260528_3@Cơ sở 2` cần `14` người). Trong `m1_logic/spec.md`, em định nghĩa các vị từ `Busy(i,j)`, `Eligible(i,j)`, `Conflict(j1,j2)`, `Cap(j)`, `Campus(j)` và 5 ràng buộc cứng: **H1** không gán hai ca trùng giờ, **H2** tôn trọng `Busy` (`15` cặp bận suy ra từ lịch gốc), **H3** đủ điều kiện `Eligible`, **H4** bỏ qua ca thiếu cơ sở, và **H5** phủ chính xác `Cap(j)` từng ca."* |
| **02:15 – 03:30** | Quay lại **Web App → Tab 1 (`Phân công & Xung đột (M1–M2)`)**. Chỉ vào **thẻ trạng thái `M1 Logic`** ở hàng trên (`SAT · MUS 2 nhóm`) và **KPI card #1** (`SAT (5/5 Cứng)`, `Busy = 15 cặp · MUS = 2 nhóm (N* = 14/18)`). Sau đó kéo xuống cuối Tab 1, **bấm mở expander `Chi tiết lõi mâu thuẫn tối tiểu (M1 MUS — Minimal Unsatisfiable Subset)`**. | *"Quay lại Web App tại Tab 1, cả trạng thái pipeline và ô KPI đầu tiên đều đọc trực tiếp từ `m1_logic/out/unsat_core.json`: lát ngày cao điểm ban đầu đạt **SAT** thỏa cả `5/5` ràng buộc cứng. Khi mở bảng **Chi tiết lõi mâu thuẫn tối tiểu (M1 MUS)** ở đây, ta thấy phép siết bất khả thỏa D3 thu hẹp tập giám thị từ `18` xuống ngưỡng `N* = 14/18`. Lõi MUS rút gọn chỉ còn đúng **2 nhóm ràng buộc tối tiểu**: `AVAIL[CB010@20260528_3@Cơ sở 2]` (họ `availability`) và `CAP_GE[20260528_3@Cơ sở 2 cần >= 14]` (họ `capacity`), kèm bảng kiểm chứng xóa từng phần tử bên dưới chứng minh bỏ bất kỳ mệnh đề nào khỏi lõi thì bài toán quay lại `SAT`."* |
| **03:30 – 04:30** | Đóng/giữ nguyên expander rồi thao tác trên **panel `Mô phỏng kịch bản What-If`**: bấm vào ô **`Giám thị vắng mặt đột xuất (khóa Busy = True mọi ca)`**, chọn lần lượt **`CB003`**, **`CB005`**, **`CB007`** (vẫn khả thi `KHẢ THI (OPTIMAL)`!), rồi chọn thêm người thứ 4 **`CB010`** $\to$ chỉ ngay vào **hộp báo lỗi màu đỏ `Kịch bản VÔ NGHIỆM (INFEASIBLE)`**. Sau đó bấm nút `x` bỏ chọn để khôi phục bảng phân công. | *"Bây giờ em kiểm chứng trực tiếp ngưỡng `N* = 14/18` ngay trên giao diện What-If: khi 3 giám thị `CB003, CB005, CB007` vắng đột xuất (còn `15` người sẵn sàng), hệ thống giải lại ngay trong vài chục mili-giây và vẫn **KHẢ THI**. Nhưng ngay khi em chọn thêm người thứ 4 là `CB010` — chỉ còn `14` giám thị rảnh — lập tức ứng dụng bật cảnh báo đỏ **Kịch bản VÔ NGHIỆM (INFEASIBLE)**! Lý do đúng với chứng minh MUS: hai ca trùng giờ lúc `13g00` đòi hỏi ít nhất `1 + 14 = 15` giám thị khác nhau, nên 14 người chắc chắn mâu thuẫn với H1 và H5. Em xóa 4 người này đi để lịch tối ưu hiện lại."* |
| **04:30 – 06:00** | Mở VS Code tại `app/views/plan.py`, thực hiện **Live App Change** (xem mục 3.2 bên dưới), nhấn `Ctrl+S`, chuyển sang Chrome bấm `Rerun`, chọn lại 4 giám thị để chứng minh thay đổi chạy tức thì. Nhắc ngắn phần đóng góp M2/M3 rồi chuyển mic cho Phúc. | *"Ngoài Module 1, em cũng phụ trách `m2_ilp/preprocess.py` giữ quyền sinh `Prefer(i,c)` duy nhất (quyết định D8) và chứng minh Bổ đề bơm cho ngôn ngữ `{#M = #A}` ở Module 3 (`pumping_proof.md`). Tiếp theo em thực hiện yêu cầu thay đổi trực tiếp trên app... [Thao tác sửa & Rerun]. Xin nhường phần Module 2 lại cho bạn **Nguyễn Quang Phúc**."* |

### 3.2. Hướng Dẫn Live App Change Mẫu Cho Long (`app/views/plan.py`)

- **Kịch bản mẫu (đề xuất khi giảng viên chưa chỉ định cứng hoặc yêu cầu nâng trải nghiệm chẩn đoán UNSAT):** *Tự động mở rộng (auto-expand) hộp chẩn đoán `Chi tiết lõi mâu thuẫn tối tiểu (M1 MUS)` mỗi khi kịch bản What-If rơi vào trạng thái `VÔ NGHIỆM` (`feasible == False`), hoặc thêm cảnh báo gợi ý số người tối thiểu cần bổ sung.*
- **Vị trí mở nhanh trong VS Code:** `app/views/plan.py` — **dòng `367`**.
- **Code TRƯỚC (`app/views/plan.py`, dòng `367`):**
  ```python
  with st.expander("Chi tiết lõi mâu thuẫn tối tiểu (M1 MUS — Minimal Unsatisfiable Subset)", expanded=False):
  ```
- **Code SAU (sửa 1 biểu thức trong 10 giây):**
  ```python
  is_infeasible = not live_sol.get("feasible", False)
  with st.expander("Chi tiết lõi mâu thuẫn tối tiểu (M1 MUS — Minimal Unsatisfiable Subset)", expanded=is_infeasible):
  ```
- **Kiểm chứng trên Chrome sau khi `Ctrl+S` $\to$ `Rerun`:** Mặc định (`0` người vắng) expander vẫn đóng gọn; khi chọn 4 giám thị (`CB003, CB005, CB007, CB010`), ngay dưới hộp lỗi đỏ `VÔ NGHIỆM`, phần `Chi tiết lõi mâu thuẫn tối tiểu` **tự động mở ra** hiển thị ngay bảng MUS 2 nhóm!
- **2 phương án dự phòng nếu giảng viên ra đề khác tại chỗ:**
  1. *Nếu yêu cầu hiện số cặp `Busy` chi tiết của ca `13g00`:* Trong `if not live_sol.get("feasible", False):` (dòng `197–204` của `plan.py`), thêm `st.info(f"Thiếu tối thiểu {max(0, 15 - (len(base_params['I']) - len(unavailable_staff)))} giám thị cho khung 13g00.")`.
  2. *Nếu yêu cầu đổi nhãn thẻ trạng thái M1 trên đầu trang:* Vào `app/app.py` dòng `783–786`, sửa nội dung chuỗi trong `b1.success(...)` (giữ nguyên cụm chữ `"M1 Logic"` để `check_m5.py` luôn xanh).

### 3.3. Câu Hỏi Phản Biện Nhanh (Long)
- *Hỏi:* Vì sao `m1_logic/unsat_core.json` cho `nguong_N_sao = 14` dù một số ngày khác nhiều giám thị hơn?
  - *Trả lời:* Vì hai ca trùng giờ lúc `13g00` (`20260528_3@CS1` cần 1 và `@CS2` cần 14) bắt buộc `15` người phân biệt theo H1; nên bất kỳ phép siết nào xuống `≤ 14` người (nhất là khi có người bận H2 ở CS2 như `CB010`) đều sinh lỗi không thể sửa.

---

## 4. Phân Đoạn 2 (06:00 – 12:00): Nguyễn Quang Phúc (`2551920`) — Module 2 (Quy Hoạch Nguyên ILP & Đối Chứng)

- **Vai trò:** Trình bày cầu nối Logic $\to$ LP (`m1_logic/bang_logic_to_lp.py`), mô hình CP-SAT 2 pha, đối chứng PuLP `60/60` + phản ví dụ LP-relaxation, và tương tác toàn bộ phần tối ưu phân công + biểu đồ đối sánh trên **Tab 1**.
- **Chuẩn bị:** Đứng tại **Tab 1 (`Phân công & Xung đột (M1–M2)`)** trên `http://localhost:8501`, đã reset What-If về mặc định (`0` người vắng, `MaxLoad = 2`).

### 4.1. Bảng Hành Động Web ↔ Lời Thuyết Minh Chi Tiết

| Mốc giờ | Hành động trực tiếp trên Web / Màn hình | Lời thuyết minh chuẩn |
|---|---|---|
| **06:00 – 07:30** | Mở nhanh `slides.pdf` Slide 4–5 (hoặc `m1_logic/bang_logic_to_lp.py` + `m2_ilp/counterexample_lp_relax.py`), sau đó quay lại Chrome **Tab 1**. | *"Em là **Nguyễn Quang Phúc (2551920)**, trình bày **Module 2 — Quy hoạch nguyên tuyến tính (ILP)** cùng cầu nối Logic sang LP và các kiểm chứng độc lập. Từ `m1_logic/bang_logic_to_lp.py`, em chuyển 6 dạng mệnh đề FOL (kéo theo, tuyển, phủ định, at-least, at-most, đúng-bằng) sang bất đẳng thức tuyến tính 0/1. Tại `m2_ilp/counterexample_lp_relax.py` (req 2.10), em dựng phản ví dụ chứng minh nếu nới lỏng biến nhị phân sang liên tục `x ∈ [0,1]` (LP-relaxation) thì nghiệm phân số `x = 0.5` thỏa mọi ràng buộc tuyến tính nhưng vô nghĩa trong thực tế gán ca. Đồng thời với `crosscheck_pulp.py`, bộ giải PuLP CBC cho kết quả khớp CP-SAT `60/60` phép thử và chính bộ đối chứng này đã phát hiện lỗi dùng `AddAbsEquality` trên biểu thức affine trước đây."* |
| **07:30 – 08:30** | Chỉ 4 thẻ KPI ở đầu **Tab 1**: `Mục tiêu Pha 2 = 3.99`, delta `-3.75 so với Lịch gốc (7.74)`, `Tải cực đại t* = 2 ca/người` (`Khoảng tải 1–2 ca · L1 = 3`), `Vi phạm mềm S1 = 0 · S2 = 0`. | *"Trên Tab 1, mô hình CP-SAT giải từ điển 2 pha: **Pha 1** cực tiểu hóa tải đỉnh `t` đạt `t* = 2 ca/người` (giảm từ mức `3` của lịch gốc); **Pha 2** giữ cố định `x <= t*` để cực tiểu hóa tổng phạt mềm `w_loc·S1 + w_load·S2 + w_fair·L1`. Kết quả thực nghiệm đạt hàm mục tiêu **`3.99`**, giảm `3.75` điểm so với lịch gốc **`7.74`**, đặc biệt triệt tiêu hoàn toàn vi phạm cơ sở `S1 = 0` và vượt tải `S2 = 0`."* |
| **08:30 – 09:45** | Thao tác trên **panel `Mô phỏng kịch bản What-If`**: **(1)** Kéo thanh trượt **`Ngưỡng tải mềm MaxLoad (ca/ngày)`** từ `2` xuống **`1`** $\to$ chỉ hộp xanh `Kịch bản KHẢ THI (OPTIMAL)` hiện ra tức thì, chỉ cột tải vẫn có `3` người làm 2 ca nên `S2` nhảy lên. **(2)** Kéo trả slider về **`2`**, thử chọn `1` người là **`CB003`** $\to$ chỉ thông báo `Giải trong ~XX ms`, rồi bấm `x` bỏ `CB003` về mặc định. | *"Tiện ích What-If còn cho phép điều phối viên thử thay đổi ngưỡng mệt mỏi mềm `MaxLoad`. Khi em kéo `MaxLoad` xuống **`1`**, do tổng nhu cầu `21` ca vượt quá `18` người nên vẫn có 3 người làm 2 ca — hộp trạng thái báo bài toán vẫn **KHẢ THI (OPTIMAL)** thỏa 5/5 ràng buộc cứng, nhưng mục tiêu Pha 2 lập tức tăng do phạt mềm S2 kích hoạt. Em trả `MaxLoad` về `2` để xem lịch tối ưu chuẩn."* |
| **09:45 – 10:45** | Cuộn xuống **panel `Ma trận phân công giám thị × ca thi`**: rê chuột qua các cột `✓`, `Bận (H2)`, `Tổng tải (ca)`, sau đó **bấm nút `Tải xuống CSV`** ở góc phải panel để trình duyệt tải tệp `iap_schedule_plan.csv`. Tiếp tục cuộn xuống **panel `Đối sánh phân phối tải: CP-SAT 2 pha vs Lịch gốc`**, rê chuột qua các cột **Cobalt (`CP-SAT 2 pha`)** và **Slate (`Lịch gốc`)** trên biểu đồ Vega-Lite để bật **tooltip** và đọc bảng 6 dòng bên phải. | *"Bên dưới là ma trận `18 giám thị × 6 ca thi` gồm đúng `21` dấu tick `✓`, cho phép xuất ngay ra tệp `iap_schedule_plan.csv` phục vụ công tác tổ chức thi. Ở biểu đồ đối sánh Vega-Lite bên dưới, ta thấy rõ ở **Lịch gốc (cột xám)**, giám thị `CB010` bị dồn tới `3` ca (`S2 = 1`, `S1 = 3` vi phạm nguyện vọng cơ sở), còn phương án **CP-SAT 2 pha (cột xanh Cobalt)** san đều cho tất cả giám thị chỉ nhận `1` hoặc `2` ca (`max = 2, min = 1`), đưa mục tiêu Pha 2 từ `7.74` xuống `3.99`."* |
| **10:45 – 12:00** | Mở VS Code tại `app/views/plan.py`, thực hiện **Live App Change** (mục 4.2 bên dưới), lưu file, sang Chrome bấm `Rerun` và tương tác ngay với điều khiển mới. Nhắc ngắn `m3_automata/strings_from_data.py` rồi chuyển mic cho Kiệt. | *"Ngoài Module 2, ở Module 3 em cũng là người trích xuất chuỗi lịch thật `73 × 27` ngày theo quy tắc `majority` và hiệu chỉnh `k = 4, c = 5` trong `strings_from_data.py`. Sau đây em thực hiện phần Live App Change trên Tab 1... [Sửa code → Save → Rerun → kiểm chứng hiệu lực]. Em xin mời bạn **Trần Tuấn Kiệt** trình bày Module 3."* |

### 4.2. Hướng Dẫn Live App Change Mẫu Cho Phúc (`app/views/plan.py`)

- **Kịch bản mẫu:** *Cho phép người dùng điều chỉnh trực tiếp trọng số công bằng `w_fair` (hoặc `w_load`) trên giao diện What-If thay vì cố định `1.33`, và thấy tổng mục tiêu Pha 2 cập nhật ngay lập tức.*
- **Vị trí mở nhanh trong VS Code:** `app/views/plan.py` — hàm `_solve_scenario_cached` (**dòng `61–75`**) và khối What-If (**dòng `164–196`**).
- **Code sửa nhanh (3 bước gọn, không phá vỡ `tools/check_m5.py`):**
  1. Dòng `65–74`, thêm tham số `custom_w_fair: float = 1.33`:
     ```python
     def _solve_scenario_cached(
         instance_json: str,
         seed_int: int,
         unavailable_tuple: tuple[str, ...],
         custom_max_load: int,
         custom_w_fair: float = 1.33,
     ) -> dict[str, Any]:
         base_params = _prepare_params_in_memory(instance_json, seed_int)
         sim_params = copy.deepcopy(base_params)
         sim_params["weights"]["w_fair"] = float(custom_w_fair)
         ...
     ```
  2. Dòng `164–189`, chia `col_cfg1, col_cfg2, col_cfg3 = st.columns([1.8, 1, 1])`, thêm slider `custom_w_fair = st.slider("Trọng số công bằng w_fair:", 0.5, 3.0, 1.33, 0.1)`, cập nhật `is_default_scenario = (not unavailable_staff) and (int(custom_max_load) == 2) and (abs(custom_w_fair - 1.33) < 1e-6)` và truyền `float(custom_w_fair)` vào `_solve_scenario_cached(...)`.
- **Kiểm chứng trên Chrome sau khi `Ctrl+S` $\to$ `Rerun`:** Kéo `w_fair` từ `1.33` lên `2.50` $\to$ hộp xanh hiện ngay `Mục tiêu` tăng từ `3.99` lên `7.50` (`3 × 2.50`) trong khi tải từng người giữ nguyên `1–2` ca!
- **2 phương án dự phòng nếu giảng viên ra đề khác tại chỗ:**
  1. *Nếu yêu cầu thêm chỉ số Jain & Gini vào bảng đối sánh `df_summary_cmp`:* Tại `app/views/plan.py` dòng `331–364`, thêm 1 dòng `{"Chỉ số": "Chỉ số công bằng Jain", "CP-SAT": round(base_metrics["jain"], 4), ...}` (hoặc tính trực tiếp từ `live_sol["load"].values()`).
  2. *Nếu yêu cầu làm nổi bật những giám thị đạt ngưỡng đỉnh `t* = 2` bằng dòng caption:* Ngay dưới `st.dataframe(df_assign, ...)` dòng `256`, thêm `st.caption(f"Số giám thị nhận 2 ca: {sum(1 for v in live_sol['load'].values() if v >= 2)}/{len(sim_params['I'])}")`.

### 4.3. Câu Hỏi Phản Biện Nhanh (Phúc)
- *Hỏi:* Vì sao bản đồ `CP-SAT` đạt `Obj = 3.99` còn `Lịch gốc` tới `7.74`?
  - *Trả lời:* Với `w_loc=0.71, w_load=1.62, w_fair=1.33`, Lịch gốc có `3` lượt sai nguyện vọng cơ sở (`S1=3` $\to 2.13$), `1` lượt vượt tải (`CB010` làm 3 ca, `S2=1` $\to 1.62$), và `L1 = 3` (`3 × 1.33 = 3.99`), tổng = `2.13 + 1.62 + 3.99 = 7.74`. CP-SAT giữ `L1 = 3` nhưng đưa cả `S1` và `S2` về `0`, nên tổng chỉ còn `3.99`.

---

## 5. Phân Đoạn 3 (12:00 – 18:00): Trần Tuấn Kiệt (`2551907`) — Module 3 (Otomat Hữu Hạn & `AddAutomaton`)

- **Vai trò:** Trình bày 4 DFA luật thời gian `R1–R4`, phép rút gọn tích Hopcroft xuống `155` trạng thái tối thiểu, kiểm chứng chuỗi thật `73 × 27` ngày, ràng buộc `AddAutomaton` trong ILP và demo tương tác toàn bộ **Tab 2**.
- **Chuẩn bị:** Nhấn chuyển sang **Tab 2 (`Chuỗi ca & Otomat (M3)`)** trên `http://localhost:8501`.

### 5.1. Bảng Hành Động Web ↔ Lời Thuyết Minh Chi Tiết

| Mốc giờ | Hành động trực tiếp trên Web / Màn hình | Lời thuyết minh chuẩn |
|---|---|---|
| **12:00 – 13:15** | Chỉ vào **thẻ trạng thái `M3 Temporal`** (`DFA đạt chuẩn · 73/73 giám thị`) và **4 thẻ KPI đầu Tab 2**. | *"Em là **Trần Tuấn Kiệt (2551907)**, trình bày **Module 3 — Otomat hữu hạn (DFA) cho các ràng buộc thời gian**. Mỗi ngày trực của một giám thị được mã hóa bằng bảng chữ cái `Σ = {M, A, N, -}` tương ứng Sáng, Chiều, Đêm và Nghỉ. Nhóm xét 4 luật chính: **R1** không quá `m = 2` ngày làm liên tiếp (`4` trạng thái), **R2** sau ca Đêm `N` phải nghỉ `-` (`3` trạng thái), **R3** tối đa `k = 4` ca trong mọi cửa sổ 7 ngày trượt (`58` trạng thái), và **R4** cân bằng Sáng–Chiều `|#M − #A| ≤ c = 5` tại mọi tiền tố (`12` trạng thái). Khi lấy tích Đề-các 4 DFA rồi rút gọn bằng thuật toán Hopcroft trong `product_minimize.py`, từ `8,352` trạng thái lý thuyết thu về `3,108` đạt tới và **tối thiểu đúng `155` trạng thái**, được kiểm chứng đủ `11,935/11,935` cặp nhân chứng Myhill–Nerode (độ dài hậu tố `|z| ≤ 10`, `0` lỗi)."* |
| **13:15 – 14:45** | Thao tác trực tiếp trên panel **`Kiểm tra chuỗi ca trực tương tác`**: lần lượt bấm từng nút trong **5 nút nạp mẫu**: **(1)** Bấm **`Hợp lệ`** (`MM--AA-N-M`) $\to$ chỉ hộp xanh **`ACCEPT`**; **(2)** Bấm **`Lỗi R1`** (`MMM`); **(3)** Bấm **`Lỗi R2`** (`NM`); **(4)** Bấm **`Lỗi R3`** (`MM-MM-M`); **(5)** Bấm **`Lỗi R4`** (`MM-MM--MM`) và chỉ xuống **bảng truy vết bước chuyển `δ(q, σ)`** nơi trạng thái rơi vào `REJECT (Trap)`. Tiếp theo tự gõ thử 1 chuỗi ngắn vào ô nhập (ví dụ **`MM-A-N-`**) để thấy kết quả đổi theo từng phím gõ. | *"Đây là trình kiểm tra chuỗi ca trực thời gian thực chạy trực tiếp hàm `chay()` trên DFA tối thiểu `155` trạng thái và 4 DFA luật lẻ `dfa_r1..dfa_r4.json`. Khi em bấm nút **`Hợp lệ`**, chuỗi `MM--AA-N-M` (10 ngày) đi qua 10 bước chuyển trạng thái và kết thúc với kết luận xanh **ACCEPT** thỏa cả 4 luật. Ngược lại, khi bấm **`Lỗi R1`** (`MMM`) — làm 3 ngày liên tiếp — bước thứ 3 rơi ngay vào trạng thái bẫy `REJECT (Trap)`. Tương tự với **`Lỗi R2`** (`NM` — sau đêm không nghỉ), **`Lỗi R3`** (`MM-MM-M` — 5 ca trong 7 ngày), và **`Lỗi R4`** (`MM-MM--MM` — lệch `#M - #A = 6 > 5`). Nếu em gõ tay chuỗi `MM-A-N-`, hệ thống kiểm chứng ngay lập tức từng bước chuyển trạng thái."* |
| **14:45 – 15:45** | Cuộn xuống panel **`Kiểm tra 73 chuỗi thực tế (27 ngày)`**, chỉ tóm tắt `42 ACCEPT · 31 REJECT trong dữ liệu Khoa`, rồi **bật công tắc (toggle) `Chỉ xem vi phạm`** để lọc bảng chỉ còn đúng `31` giám thị vi phạm (`CB002`, `CB003`, `CB004`, ...). | *"Áp dụng cùng DFA đó lên toàn bộ `73` chuỗi lịch thực tế `27` ngày của Khoa (`data/processed/m3_real_strings.json`), bảng thống kê cho thấy chỉ có **`42/73` giám thị đạt cả 4 luật** và có tới **`31` giám thị vi phạm**. Khi em bật nút gạt **`Chỉ xem vi phạm`**, bảng lập tức lọc gọn 31 người vi phạm và chỉ rõ họ vướng ở luật nào (`R1` có 28 người, `R2` có 4, `R3` có 3, `R4` có 2)."* |
| **15:45 – 16:45** | Rê chuột sang cột bên phải chỉ 3 panel: **`Bốn luật hợp thức & nhân chứng tối thiểu`**, **`Đối sánh Lịch thật vs ILP + AddAutomaton`**, và **`Chứng minh tối tiểu Myhill–Nerode`**. | *"Ở cột phải, bảng **Bốn luật hợp thức** chứng minh không có luật nào dư thừa — mỗi luật R1..R4 đều có chuỗi nhân chứng mà chỉ duy nhất nó chặn được. Bên dưới là kết quả bài toán **3.3 tích hợp `AddAutomaton` vào OR-Tools CP-SAT**: chuyển từ `42/73` giám thị hợp lệ ở lịch thật lên **`73/73` (`0` vi phạm cả 4 luật)**, đồng thời giảm tải đỉnh cá nhân `t*` từ `9` xuống **`7` ca** và giảm độ lệch cân bằng `L1` từ `86` xuống tối ưu đã chứng minh **`34`** (thu hẹp khoảng tải từ `7` chỉ còn `1`)."* |
| **16:45 – 18:00** | Mở VS Code tại `app/app.py` (hoặc `app/views/temporal.py`), thực hiện **Live App Change** (mục 5.2), `Ctrl+S`, quay lại Chrome bấm `Rerun` và thử ngay thay đổi trên Tab 2. Nhắc ngắn đóng góp M1 (`cnf_encoder.py`), M2 (`soft.py`), M4 (`calibrate.py`) rồi mời Phú. | *"Bên cạnh Module 3, em cũng là tác giả ban đầu của bộ mã hóa CNF (`cnf_encoder.py`), hàm phạt mềm (`soft.py`) và module hiệu chỉnh tham số `calibrate.py` ở Module 4. Tiếp theo em thực hiện phần Live App Change cho Tab 2... [Thực hiện & Rerun]. Em xin nhường phần Module 4 cho bạn **Nguyễn Phong Phú**."* |

### 5.2. Hướng Dẫn Live App Change Mẫu Cho Kiệt (`app/app.py`)

- **Kịch bản mẫu:** *Bổ sung cột thống kê `"Số ca làm"` và `"Số ngày nghỉ (-)"` vào bảng `Kiểm tra 73 chuỗi thực tế`, hoặc thêm 1 nút nạp mẫu nhanh thứ 6 (`"Ca đêm OK": "N-N-M-A"`) vào hàng preset.*
- **Vị trí mở nhanh trong VS Code:** `app/app.py` — **dòng `512–527`** (nút preset) hoặc **dòng `577–585`** (bảng `scan_rows`).
- **Code TRƯỚC (`app/app.py`, dòng `577–585`):**
  ```python
                    scan_rows.append({
                        "Giám thị": cb_id,
                        "Chuỗi 27 ngày": seq,
                        "R1": "✓" if r1_ok else "✗",
                        "R2": "✓" if r2_ok else "✗",
                        "R3": "✓" if r3_ok else "✗",
                        "R4": "✓" if r4_ok else "✗",
                        "DFA tích": "ACCEPT" if (r1_ok and r2_ok and r3_ok and r4_ok) else "REJECT",
                    })
  ```
- **Code SAU (thêm đúng 1 cột chỉ tiêu trong 10 giây):**
  ```python
                    scan_rows.append({
                        "Giám thị": cb_id,
                        "Số ca": sum(ch != "-" for ch in seq),
                        "Chuỗi 27 ngày": seq,
                        "R1": "✓" if r1_ok else "✗",
                        "R2": "✓" if r2_ok else "✗",
                        "R3": "✓" if r3_ok else "✗",
                        "R4": "✓" if r4_ok else "✗",
                        "DFA tích": "ACCEPT" if (r1_ok and r2_ok and r3_ok and r4_ok) else "REJECT",
                    })
  ```
- **Kiểm chứng trên Chrome sau khi `Ctrl+S` $\to$ `Rerun`:** Bảng `73` chuỗi thực tế ở Tab 2 lập tức xuất hiện cột **`Số ca`** bên cạnh mã giám thị (tổng cộng đúng `472` ca trên toàn 73 giám thị)!
- **2 phương án dự phòng nếu giảng viên ra đề khác tại chỗ:**
  1. *Nếu yêu cầu thêm 1 nút preset kiểm thử:* Tại `app/app.py` dòng `511–518`, đổi `pcols = st.columns(6)` và thêm `("Ca đêm hợp lệ", "N-N-M-A")` vào danh sách `presets`.
  2. *Nếu yêu cầu lọc theo mã giám thị trên bảng 73 người:* Ngay trước `h_left, h_right` dòng `588`, thêm `search_cb = st.text_input("Lọc mã giám thị (ví dụ CB003):", "").strip().upper()` và sau dòng `599` thêm `if search_cb: df_scan = df_scan[df_scan["Giám thị"].str.contains(search_cb)]`.

### 5.3. Câu Hỏi Phản Biện Nhanh (Kiệt)
- *Hỏi:* Vì sao ngôn ngữ `L = {#M = #A}` trên bảng chữ cái `Σ = {M, A, N, -}` không chính quy (không viết được bằng DFA)?
  - *Trả lời:* Như chứng minh ở `m3_automata/pumping_proof.md`, khi giao `L` với ngôn ngữ chính quy `M*A*` ta thu được `{M^n A^n | n ≥ 0}`; theo Bổ đề bơm với độ dài bơm `p`, chuỗi `M^p A^p` khi bơm đoạn `y = M^k (k ≥ 1)` trong tiền tố `M^p` sẽ phá vỡ cân bằng `#M = #A`, chứng tỏ `L` phi chính quy. Do đó R4 phải giới hạn biên độ bằng hằng số hữu hạn `c = 5`.

---

## 6. Phân Đoạn 4 (18:00 – 24:00): Nguyễn Phong Phú (`2551918`) — Module 4 (Hệ Động Lực Mệt Mỏi & Phân Tích Trung Thực)

- **Vai trò:** Trình bày phương trình sai phân mệt mỏi `F_{i,n+1}`, tính ổn định tiệm cận toàn cục `F* = 7/6`, vòng lặp đóng Rolling-Horizon `60` kỳ, hồi phục sau cú sốc nghỉ ốm, và **phần rà soát trung thực (`identify.py` & `fairness_ablation.py`)** qua cả **5 sub-tabs** của **Tab 3**.
- **Chuẩn bị:** Nhấn chuyển sang **Tab 3 (`Động lực Mệt mỏi (M4)`)** trên `http://localhost:8501`.

### 6.1. Bảng Hành Động Web ↔ Lời Thuyết Minh Chi Tiết

| Mốc giờ | Hành động trực tiếp trên Web / Màn hình | Lời thuyết minh chuẩn |
|---|---|---|
| **18:00 – 19:00** | Chỉ **thẻ trạng thái `M4 Dynamics`** (`F* = 1.1667 · sai số 3.3e-07`) và **4 thẻ KPI đầu Tab 3**: `Điểm cân bằng F* = 1.1667`, `Sai số hội tụ = 3.30e-07`, `Độ trải tải 60 kỳ = 0 ca (Jain = 1.000 · Vòng mở: 60 ca)`, `Hồi phục sau sốc = τ_rec = 20 kỳ ≤ 21 kỳ`. | *"Em là **Nguyễn Phong Phú (2551918)**, trình bày **Module 4 — Hệ động lực rời rạc mệt mỏi và công bằng dài hạn**. Trong bài toán phân công lặp qua nhiều kỳ, chúng em định nghĩa trạng thái mệt mỏi của giám thị `i` theo phương trình sai phân `F_{i,n+1} = a·F_{i,n} + b·ℓ_{i,n} - r·ρ_{i,n}`, trong đó `a = 0.760528` (tỷ lệ ngày nghỉ quy ước), `b = 0.339252`, `r = 0.139692`. Vì `a ∈ (0, 1)`, đây là ánh xạ co toàn cục hướng về điểm cân bằng giải tích `F* = 7/6 ≈ 1.1667`. Khi đóng vòng phản hồi bằng trọng số phạt mệt mỏi `λ_i(F_{i,n})` đưa vào `solve_week()` của M2, cả 18 quỹ đạo `F_eff` hội tụ với sai số chỉ `3.30×10⁻⁷ < 10⁻³`, đưa chênh lệch tải tích lũy sau 60 kỳ về **`0` ca** (`Jain = 1.000`)."* |
| **19:00 – 20:15** | Lần lượt bấm xem 3 sub-tab đầu của Tab 3: **(1) `Hội tụ F*`** (chỉ đồ thị `fatigue_trajectories.png` và chu kỳ xoay vòng `W = 6`); **(2) `Công bằng & Lyapunov`** (chỉ đồ thị `fairness_convergence.png`, bảng đối sánh `60` kỳ & giải thích vì sao bộ tích lũy thô `w_{n+1} = w_n + A_n x_n` thất bại); **(3) `Nhiễu loạn & Độ nhạy γ`** (chỉ `perturbation_recovery.png` và bảng độ nhạy `γ` vượt ngưỡng `w_loc = 0.71`). | *"Ở **Sub-tab Hội tụ F\***, chu kỳ xoay vòng `W = 18/gcd(18,21) = 6` kỳ luân chuyển đều `3` suất ca kép qua toàn bộ 18 giám thị. Ở **Sub-tab Công bằng & Lyapunov**, sau 60 kỳ, Vòng đóng đạt độ trải `0` ca, `Jain = 1.000`, `Gini = 0.000` so với Vòng mở bị dồn tải lệch tới **`60` ca** (`Jain = 0.9074`); đồng thời chứng minh vì sao bộ tích lũy tải thô có trị riêng `1` nên trôi vô hạn, không có điểm cân bằng. Ở **Sub-tab Nhiễu loạn & Độ nhạy γ**, khi gây cú sốc nghỉ ốm biên độ `+0.85` cho `CB003, CB005` ở kỳ 19–20, hệ vẫn thỏa `5/5` ràng buộc cứng và hồi phục về sai số `10⁻²` sau đúng **`20` kỳ** (nằm dưới cận lý thuyết **`21` kỳ**); đồng thời bảng độ nhạy chỉ ra hệ số khuếch đại `γ` cần đủ lớn để rào cản `λ` thắng ngưỡng phạt cơ sở `w_loc = 0.71`."* |
| **20:15 – 21:30** | Chuyển sang **Sub-tab 4: `Nhận dạng a & 4 Luật`** — chỉ vào đồ thị **`identify_profile.png`**, kết luận kiểm định logit `β = -0.3984, p = 0.011`, và bảng **`Tách biệt công bằng 4 luật`** (`OL, W, F, W+F`). | *"Điểm nhấn khoa học của nhóm ở **Sub-tab Nhận dạng a & 4 Luật** là sự trung thực với dữ liệu. Kết quả `m4_dynamics/identify.py` cho thấy hiệu ứng mệt mỏi ngắn hạn trên dữ liệu thật có tồn tại (`β = -0.3984, p = 0.011` ở `a_MLE = 0.0`), nhưng giá trị quy ước `a = 0.7605` (lấy theo tỷ lệ ngày nghỉ) nằm **NGOÀI vùng tin cậy 95%** `[[0.0, 0.25], [0.95, 0.95]]` (`Δℓ = -3.11`), và `F* = l̄` là ràng buộc chuẩn hóa dùng để giải `b` chứ không phải kiểm chứng độc lập. Bảng **Tách biệt công bằng 4 luật (`fairness_ablation.py`)** kiểm định thêm: ngay cả luật `F` chỉ phản hồi bằng mệt mỏi thật (không giữ sổ tải `W`) vẫn chặn độ trải tải tích lũy `≤ 2` ca (thay vì `60` ca của vòng mở), trong khi `F_raw` dao động tuần hoàn chu kỳ `6` biên độ `0.4428` với trung bình chu kỳ hội tụ về `F*`."* |
| **21:30 – 22:45** | Chuyển sang **Sub-tab 5: `Markov & Rolling-Horizon`**: chỉ ma trận Xích Markov `1,898` bước chuyển (`SLEM = 0.1607`, trộn sau `8` bước). Sau đó demo **tương tác 2 lần** ở khung bên phải: **(Lần 1)** Kéo `Hệ số phản hồi γ` về **`0.00`**, `N = 24` $\to$ bấm **`Chạy mô phỏng Rolling-Horizon`** (chỉ ngay `Spread = 24 ca` và các đường quỹ đạo phân tách hỗn loạn); **(Lần 2)** Kéo `γ` lên **`1.40`**, `N = 36` $\to$ bấm **`Chạy mô phỏng Rolling-Horizon`** (chỉ hộp xanh `Spread = 0 ca · Jain = 1.000000` và biểu đồ Vega-Lite **18 quỹ đạo màu xanh Cobalt tụ chặt về đường chuẩn `F* = 1.1667` nét đứt đỏ**!). | *"Tại **Sub-tab Markov & Rolling-Horizon**, ma trận chuyển trạng thái `3×3` (`Rest`, `Day`, `Night`) khớp đếm độc lập đúng `1,898` bước chuyển thực tế, đạt ergodic với `SLEM = 0.1607`, hội tụ phân phối dừng chỉ sau `8` bước. Ở khung mô phỏng trực tiếp bên phải, khi em đặt **`γ = 0.0` (vòng mở)** và chạy `24` kỳ, độ trải tải phình ra tới `24` ca và quỹ đạo tách rời. Ngay khi kéo **`γ = 1.40` (vòng đóng)** và chạy `36` kỳ, kết quả trả về **`Spread = 0 ca · Jain = 1.000000`**, cả 18 quỹ đạo xanh Cobalt trên đồ thị Vega-Lite đồng loạt co về đúng đường tham chiếu nét đứt đỏ `F* = 1.1667`."* |
| **22:45 – 24:00** | Mở VS Code tại `app/views/dynamics.py`, thực hiện **Live App Change** (mục 6.2), `Ctrl+S`, bấm `Rerun`, bấm lại `Chạy mô phỏng Rolling-Horizon` để thấy hiệu lực. Nhắc nhanh phần đóng góp M1–M3 (`unsat_core`, `model.py`, `product_minimize`, `regular_to_ilp`, vá `app/__init__.py`) rồi chuyển mic cho Khôi. | *"Ngoài Module 4, em phụ trách lõi giải CP-SAT 2 pha (`model.py`), `unsat_core.py`, tối thiểu hóa DFA & `AddAutomaton` ở M3 (`product_minimize.py`, `regular_to_ilp.py`) và kiểm định tích hợp `app/__init__.py`. Bây giờ em thực hiện phần Live App Change trên Tab 3... [Sửa code → Save → Rerun → bấm chạy mô phỏng]. Em xin nhường phần cuối Module 5 lại cho nhóm trưởng **Trần Anh Khôi**."* |

### 6.2. Hướng Dẫn Live App Change Mẫu Cho Phú (`app/views/dynamics.py`)

- **Kịch bản mẫu:** *Thêm công tắc `st.toggle("Hiển thị ngưỡng tải trần MaxLoad = 2.0", value=True)` ngay dưới slider `live_n` để vẽ thêm đường chuẩn nét đứt xám `y = 2.0` song song với đường đỏ `F* = 1.1667` trên biểu đồ Rolling-Horizon, hoặc mở rộng số kỳ mô phỏng tối đa từ `48` lên `60` kỳ.*
- **Vị trí mở nhanh trong VS Code:** `app/views/dynamics.py` — **dòng `322–395`**.
- **Code TRƯỚC (`app/views/dynamics.py`, dòng `322–324`):**
  ```python
  live_gamma = st.slider("Hệ số phản hồi γ:", 0.0, 2.0, 1.40, 0.10)
  live_n = st.slider("Số kỳ mô phỏng N:", 12, 48, 24, 6)
  if st.button("Chạy mô phỏng Rolling-Horizon", type="primary"):
  ```
- **Code SAU (sửa nhanh mở giới hạn 60 kỳ + hiển thị ngưỡng `2.0`):**
  ```python
  live_gamma = st.slider("Hệ số phản hồi γ:", 0.0, 2.0, 1.40, 0.10)
  live_n = st.slider("Số kỳ mô phỏng N:", 12, 60, 36, 6)
  show_cap = st.toggle("Vẽ thêm đường tham chiếu MaxLoad = 2.0", value=True)
  if st.button("Chạy mô phỏng Rolling-Horizon", type="primary"):
  ```
  Và ở mảng `"layer": [...]` (sau layer thứ hai kết thúc ở dòng `395`), thêm có điều kiện:
  ```python
  + ([{
      "data": {"values": [{"cap": 2.0, "label": "MaxLoad = 2.0"}]},
      "mark": {"type": "rule", "strokeDash": [3, 3], "strokeWidth": 1.4, "color": "#64748B"},
      "encoding": {"y": {"field": "cap", "type": "quantitative", "axis": {"title": "Mệt mỏi F_eff"}}},
  }] if show_cap else [])
  ```
- **Kiểm chứng trên Chrome sau khi `Ctrl+S` $\to$ `Rerun`:** Slider `N` mở tới `60` kỳ; bấm `Chạy mô phỏng Rolling-Horizon` thấy xuất hiện thêm đường đứt nét xám `MaxLoad = 2.0` nằm trên các quỹ đạo `F_eff` đang hội tụ về `F*`!
- **2 phương án dự phòng nếu giảng viên ra đề khác tại chỗ:**
  1. *Chỉ sửa tham số slider `γ` hoặc `N`:* Đổi `step=0.05` và mặc định `0.71` / `1.40` tại dòng `322` (rất hợp nếu được yêu cầu thử ngay ranh giới `γ ≈ 0.71`).
  2. *Thêm cột tính tỷ lệ hội tụ hoặc sai số vào bảng `df_cmp` (dòng `153–179`):* Chỉnh 1 dòng dictionary trong `df_cmp` tại Sub-tab 2.

### 6.3. Câu Hỏi Phản Biện Nhanh (Phú)
- *Hỏi:* Vì sao `γ` phải vượt một ngưỡng nhất định (quanh `w_loc = 0.71`) thì Vòng đóng mới san đều `Spread = 0 ca`?
  - *Trả lời:* Khi đổi ca giữa hai người để cân bằng mệt mỏi làm phát sinh 1 vi phạm nguyện vọng cơ sở `S1`, bộ giải CP-SAT chịu thêm chi phí `w_loc = 0.71`. Chỉ khi chênh lệch trọng số phản hồi `Δλ = λ_i - λ_k` đủ lớn vượt `0.71` thì solver mới ưu tiên xoay ca, và ngưỡng đó quan sát rõ trong bảng độ nhạy `γ` ở Sub-tab 3.

---

## 7. Phân Đoạn 5 (24:00 – 30:00): Trần Anh Khôi (`2551905`) — Module 5 (Kiến Trúc Tích Hợp Web App, Upload CSV & Tổng Kết)

- **Vai trò:** Giới thiệu kiến trúc toàn ứng dụng Module 5 (`app/`), bản deploy **Streamlit Cloud** chính thức, chứng minh bộ nhớ đệm `@st.cache_data` / `@st.cache_resource` (`disk_write=False`), demo **Upload tệp CSV trực tiếp trên Sidebar**, chạy cổng kiểm định `tools/check_m5.py` và tổng kết dự án.
- **Chuẩn bị:** Chuẩn bị sẵn tệp `data/dataset.csv` ở thư mục dễ chọn để upload nhanh ở Sidebar, và mở Terminal ở thư mục gốc repo.

### 7.1. Bảng Hành Động Web ↔ Lời Thuyết Minh Chi Tiết

| Mốc giờ | Hành động trực tiếp trên Web / Màn hình | Lời thuyết minh chuẩn |
|---|---|---|
| **24:00 – 25:15** | Mở tab trình duyệt chứa bản Cloud [https://co2011-iap-2551905.streamlit.app/](https://co2011-iap-2551905.streamlit.app/), chỉ thanh địa chỉ HTTPS công khai, sau đó chuyển sang `http://localhost:8501` và mở `app/app.py` trong VS Code chỉ nhanh `_ensure_fast_runtime_artifacts`, `_load_json_cached`, `try/except ImportError` của Task 24. | *"Em là **Trần Anh Khôi (2551905)** — trưởng nhóm và phụ trách chính **Module 5 (Web App tích hợp M1–M5)**. Như thầy/cô thấy trên thanh địa chỉ, chúng em đã triển khai thành công ứng dụng lên **Streamlit Community Cloud** chạy Python 3.12 tại `co2011-iap-2551905.streamlit.app`. Về kiến trúc trong `app/app.py`, giao diện sử dụng theme **Modern Swiss Workbench** (`Be Vietnam Pro` + `JetBrains Mono` cấu hình tại `.streamlit/config.toml`), không ghi cứng số liệu giả lập: cả 4 thẻ trạng thái đầu trang và bảng **Tình trạng Pipeline** bên sidebar đều suy diễn trực tiếp từ các tệp JSON kết quả thật. Toàn bộ thao tác đọc JSON dùng `@st.cache_data` theo `mtime`, kết hợp `@st.cache_resource` ở `_ensure_fast_runtime_artifacts` giúp bản clone sạch chạy ngay mà vẫn bảo toàn `disk_write = False` (không ghi đè ổ đĩa mỗi lần rerun)."* |
| **25:15 – 26:45** | Thao tác trên **Sidebar**: đổi radio **`Nguồn dữ liệu`** từ `Dữ liệu chuẩn Khoa` sang **`Tải lên tệp CSV mới`** $\to$ bấm `Browse files` chọn tệp **`data/dataset.csv`** (hoặc tệp CSV lịch thi thử nghiệm). Chỉ vào hộp xanh **`Đã nạp CSV: 2026-05-28 · 18 GT · 6 ca`**, đồng thời chỉ sang **Tab 1** nơi KPI đầu đổi thành **`SAT (CSV tải lên)`** (chạy `solve_sat()` trực tiếp trong bộ nhớ + `CP-SAT` trực tiếp trong bộ nhớ!). Sau đó chọn lại `Dữ liệu chuẩn Khoa`. | *"Một yêu cầu trọng tâm của Module 5 là nạp và xử lý tập dữ liệu mới mà không làm hỏng dữ liệu chuẩn của nhóm. Khi em chuyển sang **`Tải lên tệp CSV mới`** và nạp tệp `data/dataset.csv`, hàm `_build_instance_from_uploaded_csv()` tự tìm ngày cao điểm (`2026-05-28`), dựng lại lát dữ liệu hoàn toàn trong RAM (`in-memory`) — không ghi đè bất kỳ tệp nào trong `data/` — rồi gọi trực tiếp `solve_sat()` của Module 1 và `solve_week()` của Module 2 để xuất bảng phân công mới ngay trên Tab 1. Em chuyển lại về `Dữ liệu chuẩn Khoa`."* |
| **26:45 – 28:00** | Thực hiện **Live App Change** của Khôi trong VS Code trên `app/views/plan.py` (mục 7.2 bên dưới), `Ctrl+S`, bấm **`Rerun`** trên `http://localhost:8501` và thử lọc **`Cơ sở 2`** rồi **`Cơ sở 1`** trực tiếp trên bảng phân công. | *"Tiếp theo em thực hiện phần **Live App Change** trên Tab 1 theo kịch bản bổ sung bộ lọc theo cơ sở (`Cơ sở 1` / `Cơ sở 2`) cho ma trận phân công và tệp CSV tải về... [Sửa code → Save → Rerun → bấm chọn `Cơ sở 2` chỉ bảng thu gọn còn đúng 1 ca của Cơ sở 2 và nút tải CSV cập nhật theo bộ lọc]."* |
| **28:00 – 30:00** | Mở **Terminal**, chạy lệnh `.\.venv\Scripts\python.exe tools/check_m5.py` để chứng minh ứng dụng sau chỉnh sửa vẫn khởi chạy sạch (`0` ngoại lệ, `0` cảnh báo, `disk_write=False`, `5/5` thành viên đủ commit trên cả 4 module lõi). Hiển thị nhanh Slide 12 tổng kết và kết thúc video. | *"Cuối cùng, để chứng minh thay đổi vừa rồi không làm phát sinh lỗi hồi quy, em chạy bộ kiểm định tự động `tools/check_m5.py` ngay tại đây: Streamlit `AppTest` khởi chạy sạch trong dưới 2 giây với `0` ngoại lệ, `0` cảnh báo, `disk_write = False`, kiểm thử tương tác What-If khóa 4 giám thị bắt đúng `VÔ NGHIỆM`, và lịch sử git xác nhận đủ **`5/5` thành viên đều có commit trên cả 4 module lõi**. Báo cáo LaTeX/PDF (`10` trang chuẩn), `slides.pdf` (`12` slide) và toàn bộ mã nguồn tái lập bằng 1 lệnh `python run_all.py --seed 43003334` đã hoàn tất trên GitHub. Nhóm **CO2011-261-A01-2551905** xin chân thành cảm ơn thầy/cô đã theo dõi!"* |

### 7.2. Hướng Dẫn Live App Change Mẫu Cho Khôi (`app/views/plan.py`)

- **Kịch bản mẫu:** *Thêm bộ chọn `st.radio("Lọc theo cơ sở:", ["Tất cả", "Cơ sở 1", "Cơ sở 2"], horizontal=True)` ngay trên bảng ma trận `df_assign`, chỉ giữ các cột ca thi thuộc cơ sở đang chọn và cập nhật nút `Tải xuống CSV` khớp với dữ liệu vừa lọc.*
- **Vị trí mở nhanh trong VS Code:** `app/views/plan.py` — **dòng `240–256`**.
- **Code TRƯỚC (`app/views/plan.py`, dòng `256`):**
  ```python
            st.dataframe(df_assign, use_container_width=True, hide_index=True)
  ```
- **Code SAU (chèn bộ lọc ngay trước `hdr_l, hdr_r` tại dòng `241` và lọc `df_view` thay cho `df_assign` ở dòng `251` & `256`):**
  ```python
            campus_filter = st.radio(
                "Lọc cột ca thi theo cơ sở:",
                options=["Tất cả", "Cơ sở 1", "Cơ sở 2"],
                horizontal=True,
            )
            if campus_filter == "Tất cả":
                df_view = df_assign
            else:
                keep_cols = ["Giám thị", "Nguyện vọng", "Trạng thái"] + [
                    c for c in df_assign.columns if f"({campus_filter})" in c
                ] + ["Tổng tải (ca)"]
                df_view = df_assign[keep_cols]
  ```
  *(Đổi `df_assign.to_csv(...)` ở dòng `251` và `st.dataframe(df_assign, ...)` ở dòng `256` thành `df_view`.)*
- **Kiểm chứng trên Chrome sau khi `Ctrl+S` $\to$ `Rerun`:** Khi bấm `Cơ sở 2`, ma trận chỉ còn đúng 1 cột ca thi (`20260528_3@Cơ sở 2 (Cơ sở 2)` cần 14 người), nhìn cực kỳ trực quan và nút `Tải xuống CSV` tải về đúng bảng đã lọc!
- **2 phương án dự phòng nếu giảng viên ra đề khác tại chỗ:**
  1. *Nếu yêu cầu hiện ngày/giờ giải thực tế hoặc Seed trên Header (`app/app.py` dòng `771–773`):* Bổ sung 1 dòng `<div>Ngưỡng N*: 14/18 · W = 6</div>` vào `.iap-meta`.
  2. *Nếu yêu cầu thêm lựa chọn `Tải lại toàn bộ cache` ở Sidebar (`app/app.py` dòng `756`):* Thêm `if st.button("Xóa cache & tính lại"): st.cache_data.clear(); st.rerun()`.

### 7.3. Câu Hỏi Phản Biện Nhanh (Khôi)
- *Hỏi:* Làm sao chứng minh giao diện Web dùng dữ liệu thật từ solver chứ không ghi cứng kết quả mẫu?
  - *Trả lời:* Thứ nhất, mọi số KPI được đọc từ JSON đầu ra của pipeline (`unsat_core.json`, `solution.json`, `product_report.json`, `simulation.json`) — nếu xóa một tệp, `check_m5`/giao diện báo lỗi rõ thay vì hiển thị số tĩnh. Thứ hai, cả 3 tab đều chạy bài toán mới trực tiếp khi người dùng tương tác: khóa giám thị/tải CSV ở Tab 1, nhập chuỗi bất kỳ ở Tab 2, và kéo `(γ, N)` ở Tab 3.

---

## 8. Cẩm Nang Tra Cứu Nhanh Khi Giảng Viên Ra Đề Live Change Bất Ngờ (< 60 Giây)

| Giảng viên yêu cầu thay đổi gì lúc quay? | Mở đúng file | Dòng chính xác | Cách sửa tối giản nhất |
|---|---|---|---|
| **Đổi KPI / nhãn trạng thái 4 module trên đỉnh trang** | `app/app.py` | Dòng `780–809` | Sửa chuỗi f-string trong `b1.success`..`b4.success` (giữ chữ `"M1 Logic"`, `"M2 ILP"`, `"M3 Temporal"`, `"M4 Dynamics"`). |
| **Thêm thông tin / bộ điều khiển ở Sidebar** | `app/app.py` | Dòng `695–761` | Thêm `st.slider` / `st.caption` vào khối `with st.sidebar:`. |
| **Đổi trọng số mềm / ngưỡng What-If ở Tab 1** | `app/views/plan.py` | Dòng `61–75`, `164–196` | Thêm slider trong `col_cfg` và gán vào `sim_params["weights"][...]` trước khi gọi `solve_week(...)`. |
| **Lọc bảng / thêm cột / đổi nút CSV ở Tab 1** | `app/views/plan.py` | Dòng `219–256` | Thêm key vào dict `row_data` hoặc lọc DataFrame `df_assign` trước `st.dataframe(...)`. |
| **Đổi quy tắc tô màu / mở rộng Expander MUS** | `app/views/plan.py` | Dòng `367` | Đổi `expanded=False` thành `expanded=True` hoặc điều kiện `not live_sol.get("feasible", False)`. |
| **Thêm nút mẫu chuỗi / cột kiểm tra / bộ lọc ở Tab 2** | `app/app.py` *(hoặc `temporal.py`)* | Dòng `511–600` | Sửa list `presets`, thêm key vào `scan_rows`, hoặc lọc `df_scan`. |
| **Đổi ngưỡng slider `(γ, N)` / thêm đường chuẩn biểu đồ Tab 3** | `app/views/dynamics.py` | Dòng `322–395` | Sửa `st.slider(...)` tại `322–323` hoặc thêm `"mark": {"type": "rule"}` vào `"layer"` của Vega-Lite. |
| **Kiểm định nhanh app không lỗi sau khi sửa Live Change** | Terminal | — | `.\.venv\Scripts\python.exe tools/check_m5.py` ($\le 2$ giây, kiểm tra `0 ngoại lệ`). |

---

## 9. Checklist Trước & Sau Khi Bấm Quay Video

- [ ] **Chạy kiểm định sạch trước khi quay:** `.\.venv\Scripts\python.exe tools/check_m5.py` báo `0 HỎNG`.
- [ ] **Khởi động server cục bộ ổn định:** `.\.venv\Scripts\streamlit.exe run app/app.py --server.port 8501 --server.headless true` và mở sẵn Chrome ở chế độ **`Always rerun`** (nhấn Menu `⋮` góc phải trên $\to$ `Settings` $\to$ tích `Run on save`) để mỗi lần bấm `Ctrl+S` trong VS Code thì giao diện tự cập nhật mượt mà.
- [ ] **Đủ mặt 5/5 thành viên bật camera**, mỗi người tự đọc & tự gõ sửa trên màn hình chia sẻ trong phần của mình (1 người = 1 module: Long M1, Phúc M2, Kiệt M3, Phú M4, Khôi M5).
- [ ] **Hoàn tác code thử nghiệm Live Change nếu không muốn giữ vào bản nộp** (hoặc giữ lại nếu làm app tốt hơn nhưng phải chạy lại `.\.venv\Scripts\python.exe tools/check_m5.py` chắc chắn đạt `0 HỎNG`, `0 warning`, `disk_write=False` rồi mới commit + gắn tag `submission`).
- [ ] **Kiểm tra thời lượng video xuất ra:** trong khoảng **27–32 phút**, âm thanh rõ cả 5 giọng, không tua nhanh đoạn Live App Change.
