# Review Task 19 — `m4_dynamics/simulate.py`

- **Reviewer:** Trần Bùi Bảo Long (2551909)
- **Ngày kiểm tra:** 05/12/2026
- **Đối tượng:** Task 19 — Kiểm chứng số: mô phỏng, vẽ quỹ đạo, xác nhận hội tụ về F* trong dung sai
- **Tác giả code:** Nguyễn Phong Phú (2551918) & Trần Anh Khôi (2551905), theo `m4_dynamics/README.md`

## Cách kiểm tra

Tạo môi trường ảo cục bộ (Python 3.13, thư viện bản mới nhất vì bản ghim trong `requirements.txt` không cài được trên 3.13), sau đó chạy:

```powershell
.\.venv\Scripts\python.exe m4_dynamics/simulate.py
.\.venv\Scripts\python.exe tools/check_m4.py
```

## Kết quả `simulate.py` (N = 60 kỳ)

| Tiêu chí | Kết quả | Ngưỡng | Đạt |
|---|---|---|---|
| F* giải tích | 1.166667 (= 7/6) | — | — |
| F_N mô phỏng, trung bình / min / max | 1.166667 / 1.166667 / 1.166667 | — | — |
| Sai số cực đại max_i \|F_{i,N} − F*\| | 3.30e-07 | < 1e-3 | Đạt |
| Sai số trung bình chu kỳ W = 6 của F_raw | 1.63e-07 | — | Đạt |
| Hàm Lyapunov V(F^(n)) giảm đơn điệu | True | True | Đạt |
| Ràng buộc cứng H1–H5 giữ trong 60 kỳ | 5/5 | 5/5 | Đạt |
| Độ lệch tải tích lũy: vòng đóng / vòng mở | 0 ca / 60 ca | — | Đạt |

Exit code của `simulate.py`: 0.

## Kết quả `tools/check_m4.py`

**19 ĐẠT · 0 CẢNH BÁO · 0 HỎNG.**

## Đầu ra đã kiểm tra

- `m4_dynamics/out/fatigue_trajectories.png` — vòng đóng: 18 quỹ đạo hội tụ về F* = 7/6; vòng mở: tách thành hai nhóm (~2.83 và ~0.83).
- `m4_dynamics/out/fairness_convergence.png`
- `m4_dynamics/out/simulation.json`

## Ghi chú

- Đã chạy lại toàn bộ pipeline M4 nên các file trong `m4_dynamics/out/` được tạo lại.
- Không sửa nội dung `simulate.py`.

## Kết luận

Task 19 đáp ứng tiêu chí hội tụ (sai số 3.3e-07, nhỏ hơn dung sai 1e-3), tạo đủ 2 biểu đồ và `simulation.json`.
**Reviewer duyệt: ĐẠT.**
