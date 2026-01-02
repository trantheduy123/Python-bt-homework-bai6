'''
Docstring for bai-6-11
Viết chương trình cho người dùng nhập vào 1 chuỗi theo định dạng dd/MM/yyyy, xây
dựng hàm kiểm tra các thành phần ngày, tháng, năm nhập vào có hợp lệ hay không.
Thuật giải:
* Nhập:
• Chuỗi theo định dạng dd/MM/yyyy
Xuất:
Kiểm tra ngày, tháng, năm hợp lệ
* Xử lý:
Xây dựng hàm kiem_tra_ngay_thang_nam(chuoi):
Minh họа:
o Năm: là số nguyên có 2 hoặc 4 kí số
o Tháng: là số nguyên từ 1 đến 12
o Ngày: căn cứ theo tháng
이
Tháng 1, 3, 5, 7, 8, 10, 12: có 31 ngày
Tháng 4, 6, 9, 11: có 30 ngày
Tháng 2: Nếu là năm nhuận thì có 29 ngày, ngược lại có 28 ngày.
Kết quả trả về kiểu Boolean (True/False)
'''

def kiem_tra_ngay_thang_nam(chuoi):
    try:
        # Tách chuỗi theo định dạng dd/MM/yyyy
        ngay_str, thang_str, nam_str = chuoi.split('/')

        # Kiểm tra năm có 2 hoặc 4 chữ số
        if len(nam_str) not in (2, 4):
            return False

        # Chuyển sang số nguyên
        ngay = int(ngay_str)
        thang = int(thang_str)
        nam = int(nam_str)

        # Kiểm tra tháng
        if thang < 1 or thang > 12:
            return False

        # Kiểm tra năm nhuận
        nam_nhuan = (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0)

        # Xác định số ngày tối đa của tháng
        if thang in (1, 3, 5, 7, 8, 10, 12):
            max_ngay = 31
        elif thang in (4, 6, 9, 11):
            max_ngay = 30
        else:  # Tháng 2
            max_ngay = 29 if nam_nhuan else 28

        # Kiểm tra ngày
        if ngay < 1 or ngay > max_ngay:
            return False

        return True

    except:
        # Sai định dạng hoặc không chuyển được sang số
        return False


# ===== CHƯƠNG TRÌNH CHÍNH =====
chuoi = input('Nhập ngày theo định dạng dd/MM/yyyy: ')

if kiem_tra_ngay_thang_nam(chuoi):
    print('Ngày tháng năm hợp lệ')
else:
    print('Ngày tháng năm không hợp lệ')