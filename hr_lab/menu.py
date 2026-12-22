from .audit import compare
from .report import report


def menu(db):
    tables = compare(db)
    departments = tables["department"].Department.tolist()
    while True:
        print("""
1 Dữ liệu và chất lượng   2 Tìm mã nhân viên   3 Lọc phòng ban
4 Tỷ lệ theo phòng        5 Thu nhập           6 Thâm niên
7 Làm thêm giờ            8 Mức hài lòng       9 Xuất báo cáo
0 Thoát""")
        key = input("Chọn số: ").strip()
        if key in ("0","q"):
            return
        if key == "2":
            code = input("EmployeeNumber (ví dụ 1): ").strip()
            result = db.execute("SELECT * FROM employees WHERE EmployeeNumber=?", (code,))
            row = result.fetchone()
            if row:
                for field, value in zip(result.description, row):
                    print(field[0], value)
            else:
                print("Không tìm thấy mã.")
        elif key == "3":
            for i, name in enumerate(departments, 1):
                print(i, name)
            s = input("Số hoặc tên phòng, q quay lại: ").strip()
            name = next((v for i,v in enumerate(departments,1)
                         if s in (str(i),v)), None)
            if not name:
                continue
            print(tables["department"].query("Department == @name").to_string(index=False))
            rows = db.execute("""SELECT EmployeeNumber, JobRole, OverTime, Attrition
                FROM employees WHERE Department=? ORDER BY EmployeeNumber""",(name,)).fetchall()
            for i in range(0,len(rows),20):
                print("Mã | Vị trí | Làm thêm | Nghỉ")
                for row in rows[i:i+20]:
                    print(*row, sep=" | ")
                if i+20<len(rows) and input("Enter tiếp, q quay lại: ")=="q":
                    break
        elif key == "9":
            report(db)
        else:
            groups = {"1":["quality"],"4":["department"],"5":["salary","income"],
                      "6":["tenure"],"7":["overtime","department_ot","tenure_ot"],
                      "8":["satisfaction"]}
            if key not in groups:
                print("Chọn lại từ 0 đến 9.")
                continue
            print("IBM giả lập · n = số người, departed = số nghỉ, pct = tỷ lệ nghỉ (%)")
            for k in groups[key]:
                print(tables[k].round(2).to_string(index=False))
