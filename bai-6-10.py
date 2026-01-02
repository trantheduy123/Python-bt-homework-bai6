'''
Docstring for bai-6-10
Nhập:
r (bán kính)
a, b (chiều dài, chiều rộng) hình chữ nhật
*Xuất:
S, P hình tròn
S, P hình chữ nhật
Xử lý:
Xây dựng hàm tính chu vi và diện tích hình tròn (sử dụng lambda):
Ο Chu vi: r * 2 * pi
o Diện tích: r2 * pi
Với: pi: sử dụng hằng số math.pi
r: bán kính hình tròn
Xây dựng hàm tính chu vi và diện tích hình chữ nhật (sử dụng lambda):
oChu vi: (a + b) 2
o Diện tích: a * b
Với: a: chiều dài hình chữ nhật
b: chiều rộng hình chữ nhật
'''
import math
# ====== Lambda hình tròn ======
cv_hinh_tron = lambda r: r*2*math.pi
dt_hinh_tron = lambda r: r**2 *math.pi
# ====== Lambda hình chu nhat ======


cv_hinh_cn = lambda d,r: (d + r ) * 2
dt_hinh_cn = lambda d,r: d*r


print('Bạn muốn làm gì?')
print('1. Tính chu vi/diện tích hình tròn')
print('2. Tính chu vi/diện tích hình chữ nhật')
tac_vu = (input('Mời bạn chọn: '))
if tac_vu == '1':
    r = int(input('Nhap r ban kinh: '))
    print('Chu vi hình tròn:', cv_hinh_tron(r))
    print('Diện tích hình tròn:', dt_hinh_tron(r))
elif tac_vu == '2':
    d= int(input('Nhap chieu dai: '))
    r = int(input('Nhap chieu rong: '))
    print('Chu vi hình tròn:', cv_hinh_cn(d,r))
    print('Diện tích hình tròn:', dt_hinh_cn(d,r))
else:
    print('Lựa chọn không hợp lệ')
