'''
Nhập vào diện tích hình tròn. Tính và in ra bán kính của hình tròn:
Diện tích = PI * Bán kính * Bán kính
'''

import math
dientich = float(input('nhap dien tich hinh tron: '))
#lambda 
tinh_ban_kinh = lambda dientich : math.sqrt(dientich/math.pi)
result = tinh_ban_kinh(dientich)
print('Bán kính hình tròn là lambda:', result)

def tinh_dien_tich(dientich):
    r = math.sqrt(dientich / math.pi)

    print("Bán kính của hình tròn là:", r)
    return r

ket_qua = tinh_dien_tich(dientich)
print('ban kinh hinh tron la: ',ket_qua)
