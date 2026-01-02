'''
Docstring for bai-6-9

Viết chương trình tính chỉ số BMI.
Thuật giải:
* Nhập:
Chiều cao (m)
Cân nặng (kg)
Xuất:
Chỉ số BMI của cơ thể
Kết luận
Xử lý:
Xây dựng hàm tinh_bmi(can_nang, chieu_cao) có giá trị trả về là chỉ số BMI theo công thức:
BMI = Cân nặng / (Chiều cao * Chiều cao)
Xây dựng hàm danh_gia_bmi(bmi) có giá trị trả về là một chuỗi theo các điều kiện sau (có
thể chọn 1 trong 2 tiêu chuẩn trong bảng):
Phân loại
Thiếu cân (Gây)
Bình thường
Thừa cân
Béo phì
Minh họа:
Tiêu chuẩn của tổ chức Y tế
Thế giới WHO
< 18.5
18.5-24.9
25-29.9
> 30
Tiêu chuẩn dành riêng cho
người Châu Á
< 18.5
18.5-22.9
23-24.9
> 25
'''

def tinh_bmi (can_nang,chieu_cao):
    bmi = (can_nang/ (chieu_cao*chieu_cao))
    return bmi

tinh_lambda_bmi = lambda can_nang,chieu_cao: can_nang/ chieu_cao*chieu_cao

# Hàm đánh giá BMI (tiêu chuẩn Châu Á)
def danh_gia_bmi(bmi):
    if bmi <18.5:
        return ('Thiếu cân (Gây)')
    elif  18.5 <= bmi < 22.9:
        return('Bình thường')
    elif  22.9 <= bmi < 24.9:
        return ('Thừa cân')
    else :
        return ('Béo phì')
  

chieu_cao = float(input('nhap chieu cao(m): '))
can_nang = float(input('nhap can nang(kg): '))

kq_bmi= tinh_bmi (can_nang,chieu_cao)
print('Chỉ số BMI:', tinh_bmi (can_nang,chieu_cao))
kq_danhgia = danh_gia_bmi(kq_bmi)
print(danh_gia_bmi(kq_bmi))