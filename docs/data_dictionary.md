# Đọc tệp IBM

Mỗi dòng là một hồ sơ giả lập. Bảng employees giữ tên cột gốc. Đối chiếu kiểu dữ liệu tại [schema](../sql/schema.sql).

| Cột | Cách đọc |
|---|---|
| EmployeeNumber | Mã nhân viên. Không dùng số lớn nhất để đếm nhân viên |
| Attrition | Yes đã nghỉ, No ở lại trong mẫu |
| Department, JobRole, JobLevel | Phòng, chức danh, cấp bậc |
| OverTime | Có hoặc không làm thêm, không cho biết số giờ |
| MonthlyIncome | Thu nhập tháng, giữ đơn vị nguồn. Không dùng MonthlyRate thay thế |
| JobSatisfaction | Mức hài lòng với công việc từ 1 đến 4, cao hơn là hài lòng hơn |
| YearsAtCompany | Số năm tại công ty |
| TotalWorkingYears | Tổng số năm làm việc |
| YearsInCurrentRole, YearsSinceLastPromotion, YearsWithCurrManager | Số năm ở vị trí hiện tại, từ lần thăng chức và với quản lý hiện tại |
| Age, Gender, MaritalStatus | Tuổi, giới tính và tình trạng hôn nhân |
| Education, EducationField | Bậc học và lĩnh vực đào tạo |
| BusinessTravel, DistanceFromHome | Tần suất đi công tác và khoảng cách từ nhà |
| DailyRate, HourlyRate, MonthlyRate | Các trường mức theo ngày, giờ, tháng của nguồn |
| PercentSalaryHike, PerformanceRating, StockOptionLevel | Phần trăm tăng lương, đánh giá hiệu suất, cấp quyền chọn cổ phiếu |
| EnvironmentSatisfaction, RelationshipSatisfaction | Hài lòng về môi trường và quan hệ |
| JobInvolvement, WorkLifeBalance | Mức gắn kết công việc và cân bằng cuộc sống |
| NumCompaniesWorked, TrainingTimesLastYear | Số công ty từng làm và số lần đào tạo năm trước |
| EmployeeCount, StandardHours, Over18 | Các trường cố định trong mẫu, không dùng để chia nhóm |

Trong CSV kết quả, n là mẫu số hợp lệ, departed là số nghỉ, pct là phần trăm nghỉ. Các ngưỡng 5.000 và 10.000 cho thu nhập, 2 và 6 năm cho thâm niên chỉ dùng để thực hành. Giá trị đúng ngưỡng vào nhóm cao hơn.
