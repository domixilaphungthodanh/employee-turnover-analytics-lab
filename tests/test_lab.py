from unittest import TestCase
from pathlib import Path
import sqlite3
import tempfile
import re
from hr_lab.audit import compare
from hr_lab.source import ROOT
from hr_lab.db import connect, DB, prepare
from hr_lab.metrics import summary


class Groups(TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript((ROOT/"sql/schema.sql").read_text())
        self.db.executemany("""INSERT INTO employees
            (EmployeeNumber,Department,OverTime,Attrition,MonthlyIncome,YearsAtCompany,JobSatisfaction)
            VALUES (?,?,?,?,?,?,1)""", [(i,"A","Yes",s,x,y) for i,(s,x,y) in enumerate([
            ("Yes",4999,1), ("No",5000,2), ("No",10000,6), (None,0,0), ("?",0,0)])])

    def test_valid_only(self):
        t = compare(self.db)
        self.assertEqual(t["department"].n.sum(),3)
        self.assertAlmostEqual(t["department"].pct.iloc[0],100/3)
        self.assertEqual(t["quality"].unknown_status.iloc[0],2)

    def test_edges(self):
        for key in ["income","tenure"]:
            self.assertEqual(summary(self.db,key).n.tolist(),[1,1,1])

    def test_key(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO employees(EmployeeNumber) VALUES (1)")

    def test_invalid_file(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"bad.csv"
            p.write_text("bad")
            with self.assertRaises(ValueError):
                prepare(p.with_suffix(".db"),p)
            self.assertFalse(p.with_suffix(".db").exists())

    def test_empty(self):
        self.db.execute("DELETE FROM employees")
        self.assertTrue(summary(self.db,"department").empty)

    def test_original(self):
        before=DB.read_bytes()
        prepare()
        self.assertEqual(before,DB.read_bytes())
        db=connect()
        self.addCleanup(db.close)
        with self.assertRaises(sqlite3.OperationalError):
            db.execute("DELETE FROM employees WHERE 0")
        t=compare(db)
        for key in ("department","department_ot","tenure_ot"):
            self.assertEqual(t[key].n.sum(),1470)
            self.assertEqual(t[key].departed.sum(),237)
        answers=re.findall(r"~~~sql\n(.*?)\n~~~",(ROOT/"docs/solutions.md").read_text(encoding="utf8"),re.S)
        self.assertEqual(len(answers),20)
        for sql in answers:
            db.execute(sql).fetchall()
        self.assertEqual(len(db.execute((ROOT/"sql/analysis.sql").read_text()).fetchall()),6)
