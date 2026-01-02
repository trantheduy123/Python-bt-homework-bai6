'''
Docstring for bai-6-2

6.2. Giải phương trình bậc hai
✓
Yêu cầu: Xây dựng chương trình giải phương trình bậc hai:
ax² + bx + c = 0
Thuật giải:
*Nhập:
a, b, c
'''
import math
print(' Xây dựng chương trình giải phương trình bậc hai: ax² + bx + c = 0')
a = int(input('Nhap a: '))
b = int(input('Nhap b: '))
c = int(input('Nhap c: '))

def tinh_pt_bac_2(a,b,c):
    if a == 0:
        if b == 0:
            if c == 0:
                print('Phương trình vô số nghiệm')
            else:
                print('Phương trình vô nghiệm')
        else:
           
            x = -c /b
            print('Phương trình bac nhat',x)
    else:
        delta = b**2 -4 *a*c
        print('Tính delta',delta)
        if delta < 0:
            print('Phương trình vô nghiệm')
        elif delta == 0:
            x = -b/ 2* a
            print('Phương trình Nghiệm kép',x)
        else:
       
            x1 = (-b + math.sqrt(delta)) / (2 * a)
            x2 = (-b - math.sqrt(delta)) / (2 * a)
            return f'Phương trình có 2 nghiệm phân biệt x1 = {x1}, x2 = {x2}'
    
ket_qua = tinh_pt_bac_2(a,b,c)
print(ket_qua)
