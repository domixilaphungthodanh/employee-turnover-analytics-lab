from pathlib import Path
import os
import argparse
import sys
import subprocess
import venv
from contextlib import closing
from hr_lab.db import ROOT, DB, connect, prepare


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--db", type=Path, default=DB)
    p.add_argument("--notebook", action="store_true")
    args = p.parse_args()
    path = args.db.resolve()
    os.chdir(ROOT)
    os.environ.update(PYTHONUTF8="1", HR_DATABASE=str(path))
    if sys.prefix == sys.base_prefix:
        folder = ROOT / ".venv"
        exe = folder / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        if not exe.exists():
            venv.create(folder, with_pip=True)
        marker = folder / "hr-ready"
        req = (ROOT / "requirements.txt").read_bytes()
        if not marker.exists() or marker.read_bytes() != req:
            subprocess.check_call([exe,"-m","pip","install","-r","requirements.txt"])
            marker.write_bytes(req)
        return subprocess.call([exe, __file__, "--db", path] + (["--notebook"] if args.notebook else []))
    prepare(path)
    if args.notebook:
        return subprocess.call([sys.executable,"-m","notebook","--ServerApp.root_dir="+str(ROOT),
                                "notebooks/02_analysis.ipynb"])
    from hr_lab.menu import menu
    with closing(connect(path)) as db:
        menu(db)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
