# Module 2 — Quy hoạch Tuyến tính Nguyên (LP / ILP, Yêu cầu 2.1–2.10)

Chạy toàn bộ Module 2:
```powershell
python run_all.py --seed $(cat data/seed.txt) --stage m2
```
Tự kiểm định toàn diện:
```powershell
python tools/check_m2.py
```

---

## 1. Cấu trúc Mô hình Toán học (CP-SAT Từ điển 2 Pha)

- **Tập hợp & Tham số (`preprocess.py`, YC 2.1 & 2.6):** Trích trực tiếp từ lát dữ liệu thật ngày `28/05/2026` (`data/instance_slice.json`): $|I| = 18$ giám thị, $|J| = 6$ ca thi (đơn vị `(MS Ca thi, Cơ sở)` theo D1), tổng sức chứa $\sum_{j \in J} \text{Cap}(j) = 21$ lượt, 1 cặp ca chồng giờ lúc 13g00 (`20260528_3@Cơ sở 1` và `@Cơ sở 2`), 15 cặp lịch bận suy từ lịch gốc (D4). Chủ sở hữu duy nhất sinh nguyện vọng vị trí 3 loại (`near_cs1`, `near_cs2`, `balanced`) từ `seed = 43003334` (D8).
- **Biến quyết định (`model.py`, YC 2.2):** $x_{i,j} \in \{0, 1\}$ (108 biến nhị phân), tải từng giám thị $\ell_i = \sum_{j \in J} x_{i,j}$, đỉnh tải $t = \max_{i \in I} \ell_i$.
- **5 Ràng buộc Cứng (YC 2.4 — dịch 1-1 từ `m1_logic/spec.md`):** H1 (không trùng ca chồng giờ), H2 (tôn trọng lịch bận), H3 (đủ điều kiện), H4 (toàn vẹn cơ sở), H5 (đúng sĩ số $\sum_i x_{i,j} = \text{Cap}(j)$).
- **2 Ràng buộc Mềm (`soft.py`, YC 2.5):** Trọng số rút duy nhất từ `tools/make_seed.py CO2011-261-A01-2551905 --weights`:
  $$w_{\text{loc}} = 0.71, \qquad w_{\text{load}} = 1.62, \qquad w_{\text{fair}} = 1.33$$
  - **S1:** Phạt vị trí $w_{\text{loc}} \sum_{i,j : \text{campus}(j) \neq \text{prefer}(i)} x_{i,j}$ (`balanced` có `prefer_campus = None` nên không bị phạt).
  - **S2:** Phạt vượt ngưỡng mệt mỏi $w_{\text{load}} \sum_i \max(0, \ell_i - \text{MaxLoad}_i)$ với $\text{MaxLoad}_i = 2$.
- **Hàm mục tiêu Từ điển 2 Pha (YC 2.3 & 2.7, Quyết định D9):**
  1. **Pha 1:** Tối thiểu hóa đỉnh tải $\min t$ với $t \ge \ell_i\;\forall i \implies t^* = 2$.
  2. **Pha 2:** Cố định $t \le t^*$, tối thiểu hóa $w_{\text{fair}} \sum_i |\ell_i - q| + w_{\text{loc}} S_1 + w_{\text{load}} S_2 + \sum_i \lambda_i \ell_i$ với $q = \lfloor 21/18 \rfloor = 1$ (biến phản hồi `lambdas` để tái dùng trực tiếp cho Module 4).

---

## 2. Cấu trúc Tệp & Phân công

| Yêu cầu | Tệp | Người phụ trách | Nội dung chính |
|---|---|---|---|
| 2.1, 2.6 | `m2_ilp/preprocess.py` | 2551909 Trần Bùi Bảo Long | Trích `I, J, capacity, busy, campus` + sinh `preferences.json` từ seed (D8) |
| 2.2–2.4, 2.7 | `m2_ilp/model.py` | 2551918 Nguyễn Phong Phú | Mô hình CP-SAT 2 pha, hàm `solve_week(params, lambdas)`, tự kiểm 5/5 ràng buộc cứng |
| 2.5 | `m2_ilp/soft.py` | 2551907 Trần Tuấn Kiệt *(Phú vá trọng số & MaxLoad)* | Xây dựng biểu thức phạt S1, S2 theo đúng trọng số `make_seed.py` |
| 2.8 | `m2_ilp/crosscheck_pulp.py` | 2551920 Nguyễn Quang Phúc | Đối chứng CP-SAT vs PuLP CBC (60/60 cấu hình khớp) + nới H5 khi infeasible |
| 2.9 | `m2_ilp/baseline.py`, `benchmark.py` | 2551918 Nguyễn Phong Phú *(Khôi rà soát)* | Trích lịch gốc thật làm baseline và đối sánh công bằng trên cùng hàm `chi_so()` |
| 2.10 | `m2_ilp/counterexample_lp_relax.py` | 2551920 Nguyễn Quang Phúc | 4 phản ví dụ mô hình sai: LP-relaxation ($x=0.5$, gap $0.5$), Clique, bỏ overlap, dữ liệu thật |

---

## 3. Kết quả Thực nghiệm Chính (Seed `43003334`, Ngày `28/05/2026`)

| Chỉ số công bằng & Mục tiêu | CP-SAT 2 Pha (M2) | Lịch gốc (Baseline) | Kết quả |
|---|---:|---:|---|
| 5/5 Ràng buộc cứng (H1–H5) | **ĐẠT (5/5)** | ĐẠT (5/5) | Cùng miền nghiệm hợp lệ |
| Tải lớn nhất ($\max_i \ell_i$) | **2** | 3 (`CB010`) | **Thắng** |
| Khoảng tải ($\max - \min$) | **1** (`1–2`) | 2 (`1–3`) | **Thắng** |
| Độ lệch $L_1$ quanh $q=1$ | **3** | 3 | Hòa |
| Chỉ số công bằng Jain ($\uparrow$) | **0.9074** | 0.8448 | **Thắng** |
| Hệ số bất bình đẳng Gini ($\downarrow$) | **0.1190** | 0.1296 | **Thắng** |
| Vi phạm S1 (cơ sở) / S2 (vượt tải) | **0 / 0** | 3 / 1 | **Thắng cả 2** |
| Tổng phạt có trọng số (Pha 2) | **3.99** | 7.74 | **Thắng (-48.4%)** |
| Runtime trung vị CP-SAT (5 lần) | **0.024s** | — | 60/60 đối chứng PuLP khớp |
