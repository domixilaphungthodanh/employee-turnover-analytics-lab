import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hr_lab.db import DB, prepare

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default=DB)
    parser.add_argument("--input", help="CSV hoặc ZIP Kaggle")
    args = parser.parse_args()
    prepare(args.db, args.input)

