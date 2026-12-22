# Tình hình nghỉ việc trong mẫu IBM

[Nguồn giả lập trên Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset). Mỗi người có trạng thái Yes hoặc No đóng góp một lần vào mẫu số của nhóm.

1. Có 237/1470 người nghỉ (16.12%).
2. Research & Development có nhiều người nghỉ nhất (133/961). Sales có tỷ lệ cao nhất (92/446, 20.63%).
3. Nhóm có làm thêm giờ ghi nhận 127/416 (30.53%), nhóm còn lại 110/1054 (10.44%). Chênh lệch 20.09 điểm phần trăm.

## Khi tách theo phòng ban

- Human Resources · Có làm thêm 29.41% và không làm thêm 15.22%.
- Research & Development · Có làm thêm 27.31% và không làm thêm 8.55%.
- Sales · Có làm thêm 37.50% và không làm thêm 13.84%.

![So sánh trong từng phòng](department_ot.png)

Hãy kiểm tra tiếp thâm niên trong tenure_ot.csv. Nhóm nhỏ dễ thay đổi tỷ lệ chỉ với vài người. Chưa thể kết luận làm thêm giờ gây nghỉ việc. Dữ liệu thiếu ngày nghỉ nên các tỷ lệ chỉ mô tả mẫu, không tính theo năm.
