from datetime import datetime
import sys
# nhập thông tin bệnh nhân và kiểm tra an toàn dữ liệu
name_patient = input('nhập tên bệnh nhân: ')
if name_patient == "":
    print('không được rỗng')
    sys.exit()
year = int(input('nhập năm sinh: '))
if year < 1900 and year > (datetime.now().year):
    print('năm sinh phải trong ngày hợp lệ')
    sys.exit()
day = int(input('nhập số ngày bị bệnh: '))
if day < 0 :
    print('ngày phải lớn hơn hoặc bằng 0')
    sys.exit()
temperature =float(input('nhập nhiệt độ cơ thể: '))
if temperature < 30 and temperature > 50:
    print('nhiệt độ phải nằm trong khoảng 30 - 50')
    sys.exit()
price = float(input('nhập chi phí khám: '))
if price < 0:
    print('chi phí phải lớn hơn 0')
    sys.exit()
# tính toán thông tin 
age = ((datetime.now().year) - year)
surcharge = (price * 0.1)
total = (surcharge + price)
# phân loại tình trạng sức khoẻ
status = ""
if temperature > 38 and day > 3 :
    status = 'nguy hiểm'
elif temperature > 38 :
    status = 'sốt cao'
elif temperature > 37 :
    status ='sốt nhẹ'
else :
    status ='bình thường'
# đánh giá mức độ nguy hiểm
priority_level = ""
if status == 'nguy hiểm':
    if age > 60 :
        priority_level ='cấp cúu'
    else :
       priority_level ='ưu tiên cao'
else :
    priority_level ='bình thường'
# đánh giá mức chi phí
total_price = "Cao" if total > 500_000 else "Thấp"

# kết quyha
print('--- kết quả ---')
print(f'tên: {name_patient}')
print(f'tuổi: {age}')
print(f'nhiệt độ: {temperature}C')
print(f'số ngày bệnh: {day}')
print('')
print(f'tình trạng: {status}')
print(f'mức độ ưu: {priority_level}')
print('')
print(f'tổng chi phí: {total}VNĐ')
print(f'mức chi phí: {total_price}')