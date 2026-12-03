#!/usr/bin/env python3
"""
m1_logic/sat_check.py — Cổng kiểm tra SAT & Minimal Unsat Core thống nhất (Yêu cầu 1.2).

Điểm vào chuẩn khớp với `CO2011-SEM261_IAP_Rubric_v1.0_STUDENTS.yaml` (mục `m1.sat`):
    python m1_logic/sat_check.py

Chạy tuần tự hai nhánh trên cùng lát dữ liệu `data/instance_slice.json`:
  1. Nhánh SAT (khả thỏa): gọi `m1_logic.cnf_encoder.solve_sat` và xác nhận trả về
     đúng 21 lượt gán hợp lệ trên 18 giám thị × 6 ca.
  2. Nhánh UNSAT (bất khả thỏa): gọi `m1_logic.unsat_core.main` trích Minimal
     Unsatisfiable Subset (MUS) tại ngưỡng N* = 14/18 và kiểm chứng 100% tính tối thiểu.

Thoát 0 khi cả hai nhánh đều ĐẠT; thoát 1 nếu bất kỳ kiểm tra nào thất bại.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parent.parent
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from m1_logic.cnf_encoder import solve_sat
from m1_logic import unsat_core


def main(argv: list[str] | None = None) -> int:
    inst_path = REPO / "data" / "instance_slice.json"
    if not inst_path.exists():
        from m1_logic.slice_builder import run_slice_builder

        seed_path = REPO / "data" / "seed.txt"
        seed_raw = seed_path.read_text(encoding="utf-8-sig").strip() if seed_path.exists() else "43003334"
        data = run_slice_builder(seed_raw=seed_raw, quiet=True)
    else:
        data = json.loads(inst_path.read_text(encoding="utf-8-sig"))

    # 1. Nhánh SAT: trả về model hợp lệ
    sat_res = solve_sat(data)
    expected_cap = sum(int(v) for k, v in data["capacity"].items() if data.get("campus_of", {}).get(k))
    if sat_res["status"] != "SAT" or len(sat_res["assignments"]) != expected_cap:
        print(
            f"[sat_check] LỖI nhánh SAT: status={sat_res['status']}, "
            f"assignments={len(sat_res['assignments'])} != expected={expected_cap}",
            file=sys.stderr,
        )
        return 1

    print(
        f"[sat_check] Nhánh SAT: ĐẠT — {len(sat_res['assignments'])} lượt gán hợp lệ "
        f"({sat_res['stats']['num_vars']} biến, {sat_res['stats']['num_clauses']} mệnh đề, "
        f"{sat_res['stats']['total_time_s']}s)"
    )

    # 2. Nhánh UNSAT: trích và chứng minh Minimal Unsat Core (MUS)
    saved_argv = sys.argv
    try:
        sys.argv = ["unsat_core.py", str(inst_path)]
        rc = unsat_core.main()
    finally:
        sys.argv = saved_argv

    if rc != 0:
        print(f"[sat_check] LỖI nhánh UNSAT/MUS (rc={rc})", file=sys.stderr)
        return rc

    mus_path = REPO / "m1_logic" / "out" / "unsat_core.json"
    mus_data = json.loads(mus_path.read_text(encoding="utf-8"))
    all_min_ok = all(row.get("dat", False) for row in mus_data.get("kiem_chung_toi_thieu", []))
    if not mus_data.get("unsat_core") or not all_min_ok:
        print("[sat_check] LỖI: lõi MUS rỗng hoặc chưa đạt chứng minh tối thiểu", file=sys.stderr)
        return 1

    print(
        f"[sat_check] Nhánh UNSAT/MUS: ĐẠT — lõi tối thiểu {len(mus_data['unsat_core'])} nhóm "
        f"(N* = {mus_data['phep_siet']['nguong_N_sao']}/{mus_data['phep_siet']['tong_giam_thi']}), "
        f"kiểm chứng tối thiểu 100% ĐẠT."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
