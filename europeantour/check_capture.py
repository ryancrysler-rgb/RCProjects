#!/usr/bin/env python3
"""Regression check for the DP World shot capture (2026-12-15), like pgatour/inhouse/check_qschool.py.

Reference: Abu Dhabi R4, Jon Rahm (tracker event 1440, team 45), captured 8 Nov 2026, whose 67 rows sit in
SHOT_BY_SHOT_abu-dhabi-aldar-championship-2026.csv and match the site's card on all 18 holes.

    python3 check_capture.py          offline: rebuild the saved R4 capture in a temp folder, compare row by row
    python3 check_capture.py --live   re-capture R4 from the tracker with auto_capture.py (~2.5 min), compare
    PLANT=1 python3 check_capture.py  control: one planted wrong distance must turn it red

Prints DIFFERENCES: 0 when the build (and, with --live, the capture) still gives the same shots as the reference.
Nothing in this folder is written: everything runs in a temp copy.
"""
from __future__ import annotations

import csv
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
EVENT = "abu-dhabi-aldar-championship-2026"
RUN = "run_20261108_132139_abu-dhabi-aldar-championship-2026_r4"
URL = f"https://www.europeantour.com/dpworld-tour/{EVENT}/leaderboard?round=4"


def rows(path: Path, round_no: str = "4") -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return [r for r in csv.DictReader(fh) if r["round"] == round_no]


def main() -> int:
    live = "--live" in sys.argv
    work = Path(tempfile.mkdtemp(prefix="dpw-check-"))
    try:
        for f in HERE.glob("*.py"):
            shutil.copy(f, work)
        (work / "captured").mkdir()
        if live:
            cmd = [sys.executable, "auto_capture.py", "--url", URL, "--player", "Rahm", "--rounds", "4",
                   "--event-id", "1440", "--team", "45"]
        else:
            shutil.copytree(HERE / "captured" / RUN, work / "captured" / RUN)
            cmd = [sys.executable, "build_shots.py"]
        out = subprocess.run(cmd, cwd=work, stdin=subprocess.DEVNULL, capture_output=True, text=True)
        built = work / f"SHOT_BY_SHOT_{EVENT}.csv"
        if not built.exists():
            print(out.stdout[-2000:], out.stderr[-2000:])
            print("DIFFERENCES: no CSV built")
            return 1
        mine, ref = rows(built), rows(HERE / f"SHOT_BY_SHOT_{EVENT}.csv")
        if os.environ.get("PLANT"):   # control: a planted defect must turn the check red
            mine[10] = dict(mine[10], distanceToPin_yds="999")
        keys = [k for k in ref[0] if k in mine[0]]
        if not keys or "distanceToPin_yds" not in keys:
            print("DIFFERENCES: the CSV columns changed"); return 1
        bad = 0 if len(mine) == len(ref) else 1
        print(f"rows: built {len(mine)}, reference {len(ref)}")
        for i, (a, b) in enumerate(zip(mine, ref)):
            d = {k: (a[k], b[k]) for k in keys if a[k] != b[k]}
            if d:
                bad += 1
                if bad <= 3:
                    print(f"  row {i} hole {b['hole']} shot {b['shot']}: {d}")
        card = "matches the site's scorecard on all 18 holes" in out.stdout
        print("card check:", "all 18 holes match the site's card" if card else "NOT confirmed")
        bad += not card
        if live:
            print("capture exit code:", out.returncode)
            bad += out.returncode != 0
        print("DIFFERENCES:", bad)
        return 1 if bad else 0
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
