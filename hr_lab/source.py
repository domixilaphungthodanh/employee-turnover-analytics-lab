from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "database/hr.db"
HANDLE = "pavansubhasht/ibm-hr-analytics-attrition-dataset"
URL = "https://www.kaggle.com/api/v1/datasets/download/" + HANDLE
NAME = "WA_Fn-UseC_-HR-Employee-Attrition.csv"
DIGEST = "a5c31e38bd7fafc9bc333884eb181b06b41b8e5e488e8f7ccb27199fb3be7659"


def source(path=None):
    dest = ROOT / "data/raw" / NAME
    if path or dest.exists():
        data = Path(path or dest).read_bytes()
    else:
        with urlopen(URL, timeout=60) as response:
            data = response.read()
    if data.startswith(b"PK"):
        with ZipFile(BytesIO(data)) as archive:
            data = archive.read(NAME)
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("CSV khác bản đã kiểm tra. Xem nguồn trong README.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return dest
