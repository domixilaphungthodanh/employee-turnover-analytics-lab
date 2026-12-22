from pathlib import Path
from .audit import compare
from .plots import plots
from .source import ROOT, HANDLE


def report(db, out=ROOT / "outputs"):
    tables = compare(db)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for key, df in tables.items():
        df.to_csv(out / (key+".csv"), index=False, encoding="utf-8-sig")
    plots(tables, out)
    dept = tables["department"]
    n, left = dept.n.sum(), dept.departed.sum()
    top = dept.loc[dept.pct.idxmax()]
    most = dept.loc[dept.departed.idxmax()]
    ot = tables["overtime"].set_index("OverTime")
    a, b = ot.loc["Yes"], ot.loc["No"]
    details = []
    for name, group in tables["department_ot"].groupby("Department"):
        x = group.set_index("OverTime")
        details.append(f"- {name} · Có làm thêm {x.loc['Yes','pct']:.2f}% và không làm thêm {x.loc['No','pct']:.2f}%.")
    text = f"""# Tình hình nghỉ việc trong mẫu IBM

[Nguồn giả lập trên Kaggle](https://www.kaggle.com/datasets/{HANDLE}). Mỗi người có trạng thái Yes hoặc No đóng góp một lần vào mẫu số của nhóm.

1. Có {left}/{n} người nghỉ ({100*left/n:.2f}%).
2. {most.Department} có nhiều người nghỉ nhất ({most.departed}/{most.n}). {top.Department} có tỷ lệ cao nhất ({top.departed}/{top.n}, {top.pct:.2f}%).
3. Nhóm có làm thêm giờ ghi nhận {a.departed:.0f}/{a.n:.0f} ({a.pct:.2f}%), nhóm còn lại {b.departed:.0f}/{b.n:.0f} ({b.pct:.2f}%). Chênh lệch {a.pct-b.pct:.2f} điểm phần trăm.

## Khi tách theo phòng ban

{chr(10).join(details)}

![So sánh trong từng phòng](department_ot.png)

Hãy kiểm tra tiếp thâm niên trong tenure_ot.csv. Nhóm nhỏ dễ thay đổi tỷ lệ chỉ với vài người. Chưa thể kết luận làm thêm giờ gây nghỉ việc. Dữ liệu thiếu ngày nghỉ nên các tỷ lệ chỉ mô tả mẫu, không tính theo năm.
"""
    (out / "HR_Analysis_Report.md").write_text(text, encoding="utf-8")
    print(out.resolve())
