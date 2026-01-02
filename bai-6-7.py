'''
Docstring for bai-6-7
Viết chương trình cho phép nhập vào tháng (thang) và năm (nam). Thực hiện các yêu
cầu sau:
o Kiểm tra năm nhập vào có phải là năm nhuận không?
o Tháng và năm nhập vào có bao nhiêu ngày?
o Ngày cuối cùng của tháng và năm nhập vào là thứ mấy?
o Ngày Chủ nhật đầu tiên của tháng và năm nhập vào là ngày mấy?
o In ra lịch của tháng đó
Thuật giải:
* Nhập:
thang, nam
Xuất:
Thực hiện theo các yêu cầu trên

'''
import calendar
from datetime import date

thang = int(input('Nhap thang: '))
nam = int(input('Nhap nam: '))


if calendar.isleap(nam) == True:
     print(nam, "là năm nhuận")
else:
     print(nam, "khong là năm nhuận")

kiem_tra_nam_nhuan = lambda nam: f"{nam} la nam nhuan " if calendar.isleap(nam) else f"{nam} không là năm nhuận"

print(kiem_tra_nam_nhuan(nam))

# 2. Số ngày trong tháng
so_ngay = calendar.monthrange(nam,thang)[1]
print(f"Tháng {thang}/{nam} có {so_ngay} ngày")

# 3. Ngày cuối cùng của tháng là thứ mấy
ngay_cuoi = date(nam,thang,so_ngay)
thu_ngay_cuoi = ngay_cuoi.strftime("%A")
print("Ngày cuối cùng của tháng là:", thu_ngay_cuoi)

# 4. Ngày Chủ nhật đầu tiên của tháng
thu_dau_thang = calendar.monthrange(nam, thang)[0]  # 0 = Thứ Hai\
if thu_dau_thang == 6: # Chu nhat
     chu_nhat_dau = 1
else:
     chu_nhat_dau = 7 - thu_dau_thang
print("Ngày Chủ nhật đầu tiên của tháng là ngày:", chu_nhat_dau)

# 5. In lịch của tháng
print("\nLịch tháng", thang, "/", nam)
print(calendar.month(nam,thang))