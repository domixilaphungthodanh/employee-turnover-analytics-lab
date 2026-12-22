# Lời giải trên SQLite

AVG của biểu thức so sánh tính trung bình các giá trị 1 và 0. Với cùng nhóm hợp lệ, kết quả bằng số người nghỉ chia cho số người trong nhóm.

## 1. Xem năm mã đầu

~~~sql
SELECT EmployeeNumber FROM employees ORDER BY EmployeeNumber LIMIT 5;
~~~

## 2. Tìm người có mã 1

~~~sql
SELECT * FROM employees WHERE EmployeeNumber=1;
~~~

## 3. Đếm mã riêng

~~~sql
SELECT COUNT(DISTINCT EmployeeNumber) FROM employees;
~~~

## 4. Tìm mã trùng

~~~sql
SELECT EmployeeNumber FROM employees GROUP BY EmployeeNumber HAVING COUNT(*)>1;
~~~

## 5. Đếm trạng thái thiếu hoặc lạ

~~~sql
SELECT COUNT(*) FROM employees WHERE Attrition IS NULL OR Attrition NOT IN ('Yes','No');
~~~

## 6. Xem các chức danh có chữ Sales

~~~sql
SELECT DISTINCT JobRole FROM employees WHERE JobRole LIKE '%Sales%';
~~~

## 7. Đếm người theo phòng

~~~sql
SELECT Department,COUNT(*) FROM employees GROUP BY Department;
~~~

## 8. Đếm người nghỉ theo phòng

~~~sql
SELECT Department,COUNT(*) FROM employees WHERE Attrition='Yes' GROUP BY Department;
~~~

## 9. Đếm người ở lại

~~~sql
SELECT COUNT(*) FROM employees WHERE Attrition='No';
~~~

## 10. Tính tỷ lệ nghỉ toàn mẫu

~~~sql
SELECT 100.0*SUM(Attrition='Yes')/COUNT(*) FROM employees WHERE Attrition IN ('Yes','No');
~~~

## 11. Tính tỷ lệ theo mức hài lòng

~~~sql
SELECT JobSatisfaction,COUNT(*),100.0*AVG(Attrition='Yes') FROM employees WHERE Attrition IN ('Yes','No') GROUP BY JobSatisfaction;
~~~

## 12. Tìm phòng có hơn 100 người

~~~sql
SELECT Department,COUNT(*) FROM employees GROUP BY Department HAVING COUNT(*)>100;
~~~

## 13. Tính thu nhập trung bình theo trạng thái

~~~sql
SELECT Attrition,COUNT(MonthlyIncome),AVG(MonthlyIncome) FROM employees GROUP BY Attrition;
~~~

## 14. Tìm khoảng thu nhập theo vị trí

~~~sql
SELECT JobRole,MIN(MonthlyIncome),MAX(MonthlyIncome) FROM employees GROUP BY JobRole;
~~~

## 15. Chia nhóm dưới 2 năm và còn lại

~~~sql
SELECT CASE WHEN YearsAtCompany<2 THEN 'Mới' ELSE 'Khác' END nhom, COUNT(*) FROM employees GROUP BY nhom;
~~~

## 16. Đếm số người nghỉ làm thêm giờ

~~~sql
SELECT COUNT(*) FROM employees WHERE Attrition='Yes' AND OverTime='Yes';
~~~

## 17. So sánh làm thêm trong Sales

~~~sql
SELECT OverTime,COUNT(*),SUM(Attrition='Yes') FROM employees WHERE Department='Sales' AND Attrition IN ('Yes','No') GROUP BY OverTime;
~~~

## 18. Tính tỷ lệ theo từng năm thâm niên bằng CTE

~~~sql
WITH t AS (SELECT YearsAtCompany y, COUNT(*) n,SUM(Attrition='Yes') d FROM employees WHERE Attrition IN ('Yes','No') GROUP BY YearsAtCompany) SELECT y,n,100.0*d/n FROM t ORDER BY y;
~~~

## 19. Xếp hạng phòng theo số người nghỉ

~~~sql
SELECT Department,COUNT(*) n,RANK() OVER(ORDER BY COUNT(*) DESC) r FROM employees WHERE Attrition='Yes' GROUP BY Department;
~~~

## 20. Xếp hạng tỷ lệ nghỉ theo làm thêm trong từng phòng

~~~sql
WITH t AS (SELECT Department,OverTime,COUNT(*) n,100.0*AVG(Attrition='Yes') pct FROM employees WHERE Attrition IN ('Yes','No') GROUP BY Department,OverTime) SELECT *,DENSE_RANK() OVER(PARTITION BY Department ORDER BY pct DESC) r FROM t;
~~~
