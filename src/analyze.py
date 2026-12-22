import sys
import argparse
from contextlib import closing
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hr_lab.db import DB, ROOT, connect, check
from hr_lab.report import report

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--db", default=DB)
    p.add_argument("--out", default=ROOT/"outputs")
    args = p.parse_args()
    with closing(connect(args.db)) as db:
        check(db)
        report(db, args.out)
