#!/usr/bin/env python3
r"""tools/check_m5.py — Cổng tự kiểm định Module 5 (Web App), Báo cáo & Hồ sơ Nộp cuối.

Tác giả: 2551905 Trần Anh Khôi.
Mục tiêu:
  1. Kiểm tra cấu trúc gói app/ (bắt buộc có app/__init__.py) và import đúng thứ tự
     sys.path của `streamlit run app/app.py`.
  2. Khởi chạy thực tế ứng dụng qua `streamlit.testing.v1.AppTest`:
     - 0 ngoại lệ, 0 cảnh báo bất thường, 0 ghi đè tệp đĩa `data/processed/`.
     - Hiển thị đủ cờ trạng thái 4 module M1–M4 (rubric m5.integrates).
     - Kiểm thử tương tác What-If khóa 4 giám thị -> báo đúng `VÔ NGHIỆM`.
  3. Kiểm tra sản phẩm báo cáo (`report/main.tex`, `report/report.pdf`, `report/slides.html`,
     `report/video_script.md`): không còn `% TODO`, tồn tại đủ hình ảnh `\includegraphics`,
     và đối chiếu số liệu chủ chốt khớp JSON thực tế.
  4. Đối chiếu tiến độ sở hữu (per-module commits, AI declaration, MEETINGS.md, tags)
     để nhóm tự chấm trước hạn `submission`.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

passed = 0
warned = 0
failed = 0


def ok(msg: str) -> None:
    global passed
    passed += 1
    print(f"  [ĐẠT]      {msg}")


def warn(msg: str) -> None:
    global warned
    warned += 1
    print(f"  [CẢNH BÁO] {msg}")


def err(msg: str) -> None:
    global failed
    failed += 1
    print(f"  [HỎNG]     {msg}")


def _load_json(rel: str) -> dict:
    p = ROOT / rel
    return json.loads(p.read_text(encoding="utf-8-sig")) if p.exists() else {}


def main() -> int:
    print("=" * 74)
    print("CỔNG KIỂM ĐỊNH MODULE 5 (STREAMLIT APP) & HỒ SƠ NỘP CUỐI (SUBMISSION)")
    print("=" * 74)

    # 1. Cấu trúc tệp bắt buộc của M5
    req_app = [
        "app/__init__.py",
        "app/app.py",
        "app/views/__init__.py",
        "app/views/plan.py",
        "app/views/dynamics.py",
        "app/README.md",
    ]
    missing_app = [f for f in req_app if not (ROOT / f).exists()]
    if missing_app:
        err(f"Thiếu tệp M5 bắt buộc: {', '.join(missing_app)}")
    else:
        ok(f"Đủ {len(req_app)} tệp cốt lõi của gói app/ (gồm app/__init__.py)")

    if (ROOT / "app" / "views" / "temporal.py").exists():
        ok("Có app/views/temporal.py (Task 24 — Kiệt 2551907)")
    else:
        warn("Chưa có app/views/temporal.py (Task 24 — Kiệt 2551907); app.py đang dùng fallback đầy đủ chức năng")

    # 2. Kiểm tra import đúng thứ tự sys.path của `streamlit run app/app.py`
    chk_imp = subprocess.run(
        [
            sys.executable,
            "-c",
            "import sys; sys.path[:0] = [sys.argv[1], sys.argv[2]]; "
            "import app.views.plan, app.views.dynamics; print('OK')",
            str(ROOT),
            str(ROOT / "app"),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if chk_imp.returncode == 0 and "OK" in chk_imp.stdout:
        ok("Import app.views.* thành công theo đúng thứ tự sys.path của `streamlit run app/app.py`")
    else:
        err(f"Import app.views.* thất bại theo sys.path của Streamlit: {chk_imp.stderr[-400:]}")

    # 3. Kiểm thử chạy ứng dụng thực tế qua Streamlit AppTest
    try:
        from streamlit.testing.v1 import AppTest

        m2_cache = ROOT / "data" / "processed" / "m2_params.json"
        mtime_before = m2_cache.stat().st_mtime if m2_cache.exists() else None

        t0 = time.perf_counter()
        at = AppTest.from_file(str(ROOT / "app" / "app.py"), default_timeout=30)
        at.run()
        elapsed = time.perf_counter() - t0
        mtime_after = m2_cache.stat().st_mtime if m2_cache.exists() else None

        if len(at.exception) == 0:
            ok(f"[Autograder m5.launches] Streamlit AppTest khởi chạy sạch trong {elapsed:.2f}s (0 ngoại lệ)")
        else:
            err(f"Streamlit AppTest phát sinh {len(at.exception)} ngoại lệ: {at.exception[0].message}")

        if len(at.warning) == 0:
            ok("AppTest không có cảnh báo thiếu dữ liệu (0 warning)")
        else:
            warn(f"AppTest có {len(at.warning)} cảnh báo: {[w.value for w in at.warning[:2]]}")

        if mtime_before == mtime_after:
            ok("Tương tác đọc JSON đệm @st.cache_data không ghi đè đĩa (disk_write=False)")
        else:
            err("App ghi đè data/processed/m2_params.json khi khởi chạy — kiểm tra @st.cache_data")

        all_success = " | ".join(s.value for s in at.success)
        if all(tag in all_success for tag in ("M1 Logic", "M2 ILP", "M3 Temporal", "M4 Dynamics")):
            ok("[Rubric m5.integrates] Trang chính hiển thị đủ 4 cờ trạng thái M1, M2, M3, M4 từ file thật")
        else:
            err("Thiếu ít nhất 1 cờ trạng thái M1–M4 trên trang chính")

        # Kiểm thử tương tác What-If 4 giám thị vắng mặt -> VÔ NGHIỆM (khớp N* = 14/18)
        if len(at.multiselect) >= 1:
            at.multiselect[0].select("CB003").select("CB005").select("CB007").select("CB010").run()
            errs = [e.value for e in at.error]
            if len(at.exception) == 0 and any("VÔ NGHIỆM" in e for e in errs):
                ok("What-If Solver trực tiếp: khóa 4 giám thị (CB003, CB005, CB007, CB010) -> phát hiện đúng VÔ NGHIỆM")
            else:
                err(f"What-If 4 giám thị không báo VÔ NGHIỆM đúng kỳ vọng (exceptions={len(at.exception)}, errors={errs})")
        else:
            err("Không tìm thấy widget multiselect What-If ở Tab 1")
    except Exception as exc:
        err(f"Lỗi khi chạy Streamlit AppTest: {exc}")

    # 4. Kiểm định Báo cáo, Slide & Kịch bản Video (rv.report, rv.video)
    print("  --- Kiểm định Báo cáo, Slides & Kịch bản Video ---")
    tex_path = ROOT / "report" / "main.tex"
    if tex_path.exists():
        tex = tex_path.read_text(encoding="utf-8")
        todos = re.findall(r"TODO", tex)
        if not todos:
            ok(f"report/main.tex hoàn thiện ({len(tex.splitlines())} dòng, 0 mục TODO còn sót)")
        else:
            err(f"report/main.tex còn {len(todos)} mục TODO chưa hoàn thiện")

        # Kiểm tra mọi ảnh \includegraphics tồn tại thật
        figs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tex)
        missing_figs = [f for f in figs if not (tex_path.parent / f).resolve().exists()]
        if figs and not missing_figs:
            ok(f"Đủ {len(figs)}/{len(figs)} tệp hình ảnh trích dẫn trong report/main.tex tồn tại thật")
        else:
            err(f"Thiếu hình ảnh trong report/main.tex: {missing_figs}")

        # Đối chiếu số liệu chủ chốt giữa report/main.tex và JSON thật
        m2_sol = _load_json("m2_ilp/out/solution.json")
        m3_prod = _load_json("m3_automata/out/product_report.json")
        m3_ilp = _load_json("m3_automata/out/regular_ilp.json")
        m4_sim = _load_json("m4_dynamics/out/simulation.json")
        checks = [
            (str(m2_sol.get("objective")), "M2 objective (3.99)"),
            (str(m3_prod.get("so_trang_thai", {}).get("toi_thieu")), "M3 DFA minimal states (155)"),
            (str(m3_ilp.get("pha2", {}).get("lech_L1")), "M3 ILP L1* (34)"),
            (f"{float(m4_sim.get('calibration', {}).get('a', 0)):.6f}", "M4 param a (0.760528)"),
        ]
        mismatched = [lbl for val, lbl in checks if val not in tex]
        if not mismatched:
            ok("Đối chiếu số liệu report/main.tex khớp tuyệt đối JSON thực tế (M2 Obj, M3 155/34, M4 a)")
        else:
            err(f"Số liệu trong report/main.tex lệch hoặc thiếu so với JSON: {mismatched}")
    else:
        err("Thiếu tệp report/main.tex")

    pdf_path = ROOT / "report" / "report.pdf"
    if pdf_path.exists() and pdf_path.stat().st_size > 50_000:
        ok(f"Có bản biên dịch report/report.pdf ({pdf_path.stat().st_size // 1024} KB)")
    else:
        warn("Chưa có report/report.pdf (hoặc kích thước quá nhỏ)")

    for rel, label in (
        ("report/slides.html", "Slide thuyết trình HTML"),
        ("report/slides.pdf", "Slide thuyết trình PDF"),
        ("report/video_script.md", "Kịch bản Video 30 phút & Live Change"),
    ):
        p = ROOT / rel
        if p.exists() and p.stat().st_size > 1_000:
            ok(f"Có {rel} ({label}, {p.stat().st_size // 1024} KB)")
        else:
            warn(f"Chưa có {rel} ({label})")

    # 5. Tự rà soát Process & Ownership (thông tin cảnh báo cho nhóm trước hạn 13/12)
    print("  --- Rà soát Process & Ownership (trước hạn submission 13/12) ---")
    readme_txt = (ROOT / "README.md").read_text(encoding="utf-8")
    ai_pending = len(re.findall(r"Chờ tác giả xác nhận", readme_txt))
    if ai_pending == 0:
        ok("README.md: 0 dòng khai báo AI còn 'Chờ tác giả xác nhận'")
    else:
        warn(f"README.md còn {ai_pending} dòng 'Chờ tác giả xác nhận' (Phúc: 2, Long: 1) — chính tác giả tự điền")

    meetings_txt = (ROOT / "MEETINGS.md").read_text(encoding="utf-8")
    meet_pending = len(re.findall(r"_\(dien", meetings_txt))
    if meet_pending == 0:
        ok("MEETINGS.md: không còn ô _(dien...)_ trống")
    else:
        warn(f"MEETINGS.md còn {meet_pending} ô _(dien...)_ trống ở week-03..07 — thành viên tự điền trung thực")

    # Kiểm tra phân bố tác giả trên 4 module lõi theo git history hiện tại
    missing_mods: list[str] = []
    for mod in ("m1_logic", "m2_ilp", "m3_automata", "m4_dynamics"):
        r_git = subprocess.run(
            ["git", "shortlog", "-sn", "HEAD", "--", mod],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        authors = [line.strip() for line in r_git.stdout.splitlines() if line.strip()]
        if len(authors) < 5:
            missing_mods.append(f"{mod} ({len(authors)}/5 người)")
    if not missing_mods:
        ok("[Autograder po.all_module_contribution] Đủ 5/5 thành viên có commit trên cả 4 module lõi")
    else:
        warn(f"[po.all_module_contribution] Chưa đủ 5/5 người ở: {', '.join(missing_mods)} (cần Long 2551909 commit vào m4_dynamics/)")

    print("-" * 74)
    print(f"TỔNG KẾT MODULE 5 & SUBMISSION: {passed} ĐẠT · {warned} CẢNH BÁO · {failed} HỎNG")
    print("=" * 74)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
