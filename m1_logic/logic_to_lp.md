# Module 1 — Bảng Cầu nối Logic $\rightarrow$ LP / ILP (Yêu cầu 1.3)

**Tệp kiểm chứng thực thi:** `m1_logic/bang_logic_to_lp.py` (2551920 Nguyễn Quang Phúc)

Ánh xạ biến nhị phân: với mỗi giám thị $i \in I$ và ca thi $j \in J$, đặt biến nhị phân $x_{i,j} \in \{0, 1\}$ sao cho $x_{i,j} = 1 \iff \text{Assign}(i, j) = \text{True}$ và $\neg\text{Assign}(i, j) \iff 1 - x_{i,j} = 1$.

## 1. Bảng ánh xạ đầy đủ từ Logic bậc nhất / CNF sang ràng buộc tuyến tính 0/1

| STT | Quy tắc / Dạng mệnh đề | Biểu thức Logic / CNF | Ràng buộc tuyến tính 0/1 (ILP) | Độ phức tạp CNF vs ILP |
|---|---|---|---|---|
| 1 | **Mệnh đề tuyển tổng quát** (`clause_to_lp`) | $\bigvee_{p \in P} a_p \;\vee\; \bigvee_{q \in N} \neg a_q$ | $\sum_{p \in P} x_p + \sum_{q \in N} (1 - x_q) \ge 1$ | 1 mệnh đề $\leftrightarrow$ 1 bất đẳng thức |
| 2 | **H1 — Không trùng ca** (`no_double_booking`) | $\text{Overlap}(j, k) \land \text{Assign}(i, j) \to \neg\text{Assign}(i, k)$ $\equiv (\neg x_{i,j} \lor \neg x_{i,k})$ | $x_{i,j} + x_{i,k} \le 1 \quad \forall i \in I, (j, k) \in \text{Overlap}$ | 1 mệnh đề $\leftrightarrow$ 1 bất đẳng thức |
| 3 | **H2 — Tôn trọng lịch bận** (`availability_constraint`) | $\text{Busy}(i, j) \to \neg\text{Assign}(i, j)$ $\equiv (\neg x_{i,j})$ | $x_{i,j} = 0 \quad \forall (i, j) \in \text{Busy}$ | 1 mệnh đề đơn vị $\leftrightarrow$ 1 đẳng thức |
| 4 | **H3 — Đủ điều kiện** | $\neg\text{Eligible}(i, j) \to \neg\text{Assign}(i, j)$ | $x_{i,j} = 0 \quad \forall (i, j) \notin \text{Eligible}$ | 1 mệnh đề đơn vị $\leftrightarrow$ 1 đẳng thức |
| 5 | **H4 — Toàn vẹn cơ sở** | $\neg\exists c\,\text{AtCampus}(j, c) \to \neg\text{Assign}(i, j)$ | $x_{i,j} = 0 \quad \forall i \in I$ nếu $\text{campus}(j) = \emptyset$ | $|I|$ mệnh đề $\leftrightarrow$ $|I|$ đẳng thức |
| 6 | **H5 — Đúng sĩ số ca thi** (`exact_capacity`) | $(\exists^{=C_j}\, i)\,\text{Assign}(i, j)$ | $\sum_{i \in I} x_{i,j} = C_j \quad \forall j \in J$ | CNF vét cạn cần $\binom{|I|}{C_j+1}$ mệnh đề (với $|I|=18, C_j=2$ là $816$ mệnh đề/ca); `seqcounter` cần $O(|I|\cdot C_j)$; **ILP chỉ cần ĐÚNG 1 đẳng thức tuyến tính!** |
| 7 | **Đếm ngưỡng trên / dưới** (`at_most_k`, `at_least_k`) | $(\exists^{\le k}\, j)\,\text{Assign}(i, j)$ / $(\exists^{\ge k}\, i)\,\text{Assign}(i, j)$ | $\sum_{j \in J} x_{i,j} \le k$ / $\sum_{i \in I} x_{i,j} \ge k$ | Ràng buộc Pseudo-Boolean: gọn 1 dòng trong ILP |
| 8 | **S1 — Phạt ưu tiên cơ sở** (`location_penalty`) | $\text{Viol\_loc}(i,j) \equiv x_{i,j} \land (\text{campus}(j) \neq \text{prefer}(i))$ | Đóng góp tuyến tính $+w_{\text{loc}} \sum_{j : \text{campus}(j) \neq \text{prefer}(i)} x_{i,j}$ (hoặc $p_i \ge x_{i,j}$) | Tự nhiên tuyến tính, không cần biến phụ cho tổng vi phạm |
| 9 | **S2 — Phạt vượt tải mềm** (`fatigue_indicator` / biến vượt) | $\text{Load}(i) > \text{MaxLoad}(i) \to \text{Viol\_load}(i)$ | Dạng lượng vượt (M2 `soft.py`): $v_i \ge \sum_{j \in J} x_{i,j} - \text{MaxLoad}(i),\; v_i \ge 0$, cộng $+w_{\text{load}} \sum_i v_i$.<br>Dạng cờ nhị phân Big-M (`bang_logic_to_lp.py`): $\text{load}_i - \theta \le M f_i,\; \theta - \text{load}_i \le M(1 - f_i)$ với $M = |J|$ | Tuyến tính hóa chặt bằng miền biến $v_i \ge 0$ giúp tránh Big-M lỏng |

## 2. Đối chiếu Worked Example (Đề bài §2 Module 1)

Với 2 giám thị $\{CB1, CB2\}$, 1 ca $s$ cần đúng 1 người, $\text{Busy}(CB1, s) = \text{True}$:
- **CNF:** $(\neg a_1) \land (a_1 \lor a_2) \land (\neg a_1 \lor \neg a_2) \implies a_1 = 0, a_2 = 1$.
- **ILP:** $x_{CB1, s} = 0$ và $x_{CB1, s} + x_{CB2, s} = 1 \implies x_{CB1, s} = 0, x_{CB2, s} = 1$.
- Kiểm chứng chạy thực tế qua `python m1_logic/bang_logic_to_lp.py` và `run_all.py --stage m1`: **`[m1_lp] OK - LP khop SAT (a1=0, a2=1)`**.
