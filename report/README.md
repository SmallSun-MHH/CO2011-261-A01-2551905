# Báo cáo, Slide Thuyết trình & Kịch bản Video (Module 5 / `submission`)

- **Video thuyết trình (~30 phút, 5 thành viên & Live App Change):** [Google Drive — CO2011-261-A01-2551905](https://drive.google.com/file/d/1_FpGu7eXVwbGLAEfbyKuHqS31e5feQJF/view?usp=sharing)
- **Ứng dụng Web Streamlit Cloud:** [https://co2011-iap-2551905.streamlit.app/](https://co2011-iap-2551905.streamlit.app/)

Tất cả số liệu, bảng biểu và đồ thị trong thư mục `report/` đều khớp 100% với đầu ra tái lập từ:
```bash
pip install -r requirements.txt && python run_all.py --seed $(cat data/seed.txt)
```

## Danh mục sản phẩm

| Tệp | Nội dung | Trạng thái |
|---|---|---|
| `report/main.tex` | Mã nguồn LaTeX hoàn chỉnh (0 mục `TODO`), sẵn sàng biên dịch trên Overleaf (`pdflatex` + `T5/vietnamese`), trích dẫn đầy đủ `[1]–[17]` và 4 hình ảnh M4 | Hoàn thiện |
| `report/report.pdf` | Bản PDF báo cáo hoàn chỉnh (A4, thân bài $\le 20$ trang + tài liệu tham khảo & phụ lục) | Đã biên dịch & kiểm định |
| `report/report_print.html` | Bản nguồn HTML in A4 đồng bộ 100% nội dung với `report/main.tex` | Hoàn thiện |
| `report/slides.html` & `report/slides.pdf` | Bộ 12 slide thuyết trình 16:9 trình bày xuyên suốt M1–M5 | Đã biên dịch |
| `report/video_script.md` | Kịch bản phân vai Video 30 phút (5 thành viên × 6 phút) + Cẩm nang sửa app trực tiếp (*Live App Change*) | Hoàn thiện |

## Kiểm định tự động
```bash
python tools/check_m5.py
```
Kiểm tra: `report/main.tex` không còn `TODO`, đủ hình ảnh `\includegraphics`, khớp số liệu với JSON thật, tồn tại `report.pdf` / `slides.pdf` / `video_script.md`, và `Streamlit AppTest` 0 ngoại lệ.
