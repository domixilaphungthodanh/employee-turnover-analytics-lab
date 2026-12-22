# Employee Turnover Analytics Lab

R&D có 133 người nghỉ việc, còn Sales có 92. Nếu chỉ nhìn số người, bạn có thể nghĩ R&D có tỷ lệ nghỉ cao hơn. Hãy thử chia cho số nhân viên của từng phòng.

| Phòng | Người nghỉ | Số người trong mẫu | Tỷ lệ |
|---|---:|---:|---:|
| Research & Development | 133 | 961 | 13,84% |
| Sales | 92 | 446 | 20,63% |
| Human Resources | 12 | 63 | 19,05% |

Sales đứng đầu về tỷ lệ. Cả ba phòng có 237 người nghỉ trong 1.470 hồ sơ, tương đương 16,12%. Thử cộng từng cột trước khi mở notebook. Nếu lấy trung bình cộng ba tỷ lệ, bạn đã cho phòng 63 người trọng số bằng phòng 961 người.

## Chạy trên Windows

Cài Python 3.12. Giải nén ZIP vào đường dẫn ngắn, chẳng hạn C:\Lab\HR. Mở thư mục chứa **run_hr.py**, gõ powershell vào thanh địa chỉ của File Explorer rồi nhấn Enter.

~~~powershell
Get-Location
Get-ChildItem
python run_hr.py
~~~

Hai lệnh đầu cho biết thư mục hiện tại và các tệp bên trong. Nếu thiếu run_hr.py, dùng `cd "C:\Lab\HR"` với đường dẫn thật của bạn. Lần đầu chạy từ Python hệ thống, chương trình tạo .venv, cài thư viện và tải dữ liệu. Nếu đang dùng môi trường ảo khác, hãy chạy `python -m pip install -r requirements.txt` trong môi trường đó trước.

Trong menu, nhập **4** để đối chiếu bảng trên. Nhập **7** để tách theo làm thêm giờ. Chọn **9** xuất báo cáo và **0** thoát. Bạn cũng có thể nhấp START_WINDOWS.cmd.

## Học bằng notebook

~~~powershell
python run_hr.py --notebook
~~~

Hoặc nhấp START_NOTEBOOK.cmd. Nếu Jupyter đang ở Running, chuyển sang Files, mở [notebooks/02_analysis.ipynb](notebooks/02_analysis.ipynb). Nhấn Shift+Enter từng ô. Đặt câu SQL trong q("""...""") ở ô Python sau khi chạy ô kết nối.

- Ngày 1. Đọc [từ điển](docs/data_dictionary.md), làm bài 01–03 trong [thư mục bài học](notebooks/lessons). Thử đổi Yes thành No.
- Ngày 2. Làm bài 04–07. Thêm OverTime vào SELECT và GROUP BY. Sáu nhóm vẫn phải có tổng cộng 237 người nghỉ. Đọc [truy vấn xếp hạng](sql/analysis.sql).
- Ngày 3. Làm bài 08, đọc [báo cáo mẫu](docs/HR_Analysis_Report.md) rồi viết ba nhận xét của bạn. Làm [20 bài tập](docs/exercises.md) trước khi xem [lời giải](docs/solutions.md). Có [bảng tra SQL](docs/sql_cheatsheet.md) khi cần.

## Tự chạy từng bước

Sau lần chạy đầu, mở PowerShell tại thư mục dự án. Tùy chọn -m chạy một module Python.

~~~powershell
.\.venv\Scripts\python.exe src/prepare_data.py
.\.venv\Scripts\python.exe src/analyze.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

Prepare giữ database/hr.db khi chạy lại. Dùng --db để chọn tệp khác cho cả ba lệnh ứng dụng. Analyze nhận --out để đổi thư mục kết quả. Mặc định outputs chứa 9 CSV, 6 PNG và HR_Analysis_Report.md. Nếu số đếm giữa SQL và pandas khác nhau hoặc tỷ lệ lệch quá 0,00000001 điểm phần trăm, chương trình dừng trước khi xuất.

## Nguồn và giới hạn

[IBM HR Analytics trên Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset) gồm hồ sơ giả lập. Tệp gốc nằm trong data/raw. [Mã tải](hr_lab/source.py) kiểm tra SHA256 của CSV. Nếu mạng chặn tải tự động, tải ZIP từ liên kết trên rồi chạy `python src/prepare_data.py --input "C:\Downloads\ibm.zip"` với đường dẫn của bạn. Giữ nguyên nội dung CSV.

Tỷ lệ nghỉ việc trong mẫu bằng số Yes chia cho số Yes và No cùng nhóm. Bảng quality.csv ghi số trạng thái lạ hoặc thiếu. Nhóm không có trạng thái hợp lệ không tham gia so sánh. Không có ngày nghỉ để tính tỷ lệ theo năm. Các chênh lệch chỉ mô tả bộ mẫu. MIT áp dụng cho mã dự án. Dữ liệu tải riêng theo điều kiện của nguồn.

Dùng `git log --oneline` và `git show <mã-commit>` trong bản clone để xem từng bước.
