'''
Docstring for bai-6-3

Viết chương trình tính diện tích tam giác bằng công thức Heron:
Gọi S là diện tích và độ dài 3 cạnh tam giác lần lượt là a, b, c
S=√p(p-a)(p-b)(p-c)
với p là nửa chu vi của tam giác:
a+b+c p= 2
Thuật giải:
* Nhập:
a, b, c

'''
import math
print(' Nhập chiều dài 3 cạnh tam giác: ')
a = int(input('Nhap a: '))
b = int(input('Nhap b: '))
c = int(input('Nhap c: '))

def tinh_s_tam_giac (a,b,c):
    if a + b > c and a + c > b and b + c > a: 
        p = (a + b + c) / 2
        s = math.sqrt(p*(p-a)*(p-b)*(p-c))
        return s
    else:
         return "Ba cạnh không tạo thành tam giác"


ket_qua = tinh_s_tam_giac (a,b,c)
print('Diện tích tam giác',ket_qua)