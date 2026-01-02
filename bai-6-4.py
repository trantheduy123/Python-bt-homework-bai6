'''
Docstring for bai-6-4

Viết chương trình cho phép nhập vào từ khóa (không phân biệt HOA thường), thực hiện
chức năng tìm kiểm và hiển thị kết quả ra màn hình. Cho danh sách:
danh_sach_thuc_uong = ['Bạc Xiu Đá', 'Freeze Trà Xanh',
'Trà Thạch Vải', 'Trà Thanh Đào',
'Cappuccino', 'Cà Phê Sữa Đá']
Thuật giải:
Nhập:
Từ khoa
Xuất:
Kết quả tìm kiếm
Minh họ:
Nhập từ khóa cần tìm: trà
T
Tìm thấy 3 thức uống với từ khóa "trà":
Freeze Trà Xanh, Trà Thạch Vải, Trà Thanh Đào
Nhập từ khóa cần tìm: nhãn
Không tìm thấy thức uống với từ khóa "nhãn"
'''
danh_sach_thuc_uong = [
    'Bạc Xiu Đá',
    'Freeze Trà Xanh'
    'Trà Thạch Vải',
    'Trà Thanh Đào',
    'Cappuccino', 
    'Cà Phê Sữa Đá'
    ]

tu_khoa = str(input('nhap tu khoa muon tim kiem: ').lower())
ket_qua= []

for thuc_uong in danh_sach_thuc_uong:
    if tu_khoa in thuc_uong.lower():
        ket_qua.append(thuc_uong)

if len(ket_qua) > 0:
    print(f'tim thay {len(ket_qua)} thuc uong voi tu khoa {tu_khoa}')
    print(','.join(ket_qua))
else: 
    print(f'Không tìm thấy thức uống với từ khóa "{tu_khoa}"')


def tim_kiem_thuc_uong(tu_khoa, danh_sach_thuc_uong):
    tu_khoa = tu_khoa.lower()
    ket_qua= []

    for thuc_uong in danh_sach_thuc_uong:
        if tu_khoa in thuc_uong.lower():
            ket_qua.append(thuc_uong)
    return ket_qua

result = tim_kiem_thuc_uong (tu_khoa,danh_sach_thuc_uong)

if len(ket_qua) > 0:
    print(f'Tìm thấy {len(ket_qua)} thức uống với từ khóa "{tu_khoa}":')
    print(', '.join(ket_qua))
else:
    print(f'Không tìm thấy thức uống với từ khóa "{tu_khoa}"')