import csv
import sqlite3
import tempfile
from pathlib import Path
from .source import DB, ROOT, source


def connect(path=DB):
    db = sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)
    db.execute("PRAGMA foreign_keys=ON")
    return db


def check(db):
    result = db.execute("""SELECT COUNT(*), COUNT(DISTINCT EmployeeNumber),
        COUNT(CASE WHEN Attrition IN ('Yes','No') THEN 1 END)
        FROM employees""").fetchone()
    if result[:2] != (1470, 1470) or db.execute("PRAGMA integrity_check").fetchone()[0] != 'ok':
        raise ValueError("Kiểm tra lại số hồ sơ và khóa nhân viên")
    print("Rows, unique IDs, valid statuses:", result)


def prepare(path=DB, raw=None):
    path = Path(path)
    if path.exists():
        db = connect(path)
        try:
            check(db)
        finally:
            db.close()
        return
    file = source(raw)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as folder:
        tmp = Path(folder) / "hr.db"
        db = sqlite3.connect(tmp)
        try:
            db.execute("PRAGMA foreign_keys=ON")
            with db, file.open(encoding="utf-8-sig", newline="") as f:
                db.executescript((ROOT / "sql/schema.sql").read_text())
                rows = csv.reader(f, strict=True)
                if next(rows) != [r[1] for r in db.execute("PRAGMA table_info(employees)")]:
                    raise ValueError("Sai cột nguồn")
                db.executemany("INSERT INTO employees VALUES (" + ",".join(["?"]*35) + ")", rows)
                check(db)
        finally:
            db.close()
        import os
        os.link(tmp, path)

