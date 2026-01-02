'''
Docstring for bai-6-6

: Viết chương trình cho phép người dùng nhập vào ngày tháng năm sinh. Xuất ra màn hình
kết quả:
O
이
Ngày sinh nhật kế tiếp là ngày mấy?
Còn bao nhiêu ngày (so_ngay) nữa là đến ngày sinh nhật lần thứ (so_lan_sinh_nhat) của
người dùng?
Thuật giải:
* Nhập:
Ngày tháng năm sinh theo dd/MM/yyyy
Xuất:
Thực hiện theo các yêu cầu trên
Quy tắc xử lý: Kiểm tra nếu như ngày sinh nhật trong năm hiện tại đã qua thì xuất ngày sinh nhật
kế tiếp sẽ là thuộc năm tiếp theo.
'''

from datetime import datetime, date

ngay_hien_tai = datetime.now()
print(ngay_hien_tai.strftime('%d-%m-%Y %H:%M:%S'))

ngay_sinh_str = input("Nhập ngày sinh (dd/MM/yyyy): ")
# Chuyển chuỗi sang kiểu ngày

ngay_sinh = datetime.strptime(ngay_sinh_str, "%d/%m/%Y").date()

homnay = date.today()

sinh_nhat_nam_nay = date(homnay.year,ngay_sinh.month,ngay_sinh.day)

# Kiểm tra sinh nhật đã qua hay chưa
if sinh_nhat_nam_nay > homnay:
    sinh_nhat_ke_tiep = sinh_nhat_nam_nay
    so_lan_sinh_nhat = homnay.year - ngay_sinh.year
else:
    sinh_nhat_ke_tiep = date(homnay.year +1, ngay_sinh.month, ngay_sinh.day)
    so_lan_sinh_nhat = homnay.year - ngay_sinh.year + 1

# Tính số ngày còn lại
so_ngay = (sinh_nhat_ke_tiep - homnay).days

print("Ngày sinh nhật kế tiếp là:", sinh_nhat_ke_tiep.strftime("%d/%m/%Y"))
print("Còn", so_ngay, "ngày nữa là đến sinh nhật lần thứ", so_lan_sinh_nhat)
