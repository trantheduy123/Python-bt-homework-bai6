'''
Docstring for bai-6-8
6.8. Tính năm âm lịch
Yêu cầu: Viết chương trình cho người dùng nhập vào năm dương lịch, tính và hiển thị kết quả năm
âm lịch.
Thuật giải:
* Nhập:
Năm dương lịch
Xuất:
Năm âm lịch
* Xử lý: Xây dựng hàm tinh_can(nam) và hàm tinh_chi(nam) theo quy tắc sau:
Tính can: Năm dương lịch chia lấy dư cho 10, kết quả dựa theo bảng sau:
Bài tập Python cơ bản _ Tháng 10/2023 Trang 20
TIT TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN
TH TRUNG TÂM TIN HỌC
T T
T
이 1 2 3 4 5 6 7 8 9
Canh Tân Nhâm Quý Giáp Ất Bính Đinh Mậu Kỷ
Tính chi: Năm dương lịch chia lấy dư cho 12, kết quả dựa theo bảng sau:
0 1 2 3 4 5 6 7 8 9 10 11
Thân Dậu Tuất Hợi Tý Sửu Dần Mão Thìn Ty Ngọ Mùi
Minh họа:
Nhập năm: 2024
Năm 2024 âm lịch là năm Giáp Thìn
|Nhập năm: 2023
Năm 2023 âm lịch là năm Quý Mão
'''
# Hàm tính Can
def tinh_can(nam):
    can = ['Canh', 'Tân', 'Nhâm', 'Quý', 'Giáp','Ất', 'Bính', 'Đinh', 'Mậu', 'Kỷ']
    return can[nam % 10]
# Hàm tính Chi
def tinh_chi(nam):
    chi = ['Thân', 'Dậu', 'Tuất', 'Hợi', 'Tý', 'Sửu','Dần', 'Mão', 'Thìn', 'Tỵ', 'Ngọ', 'Mùi']
    return chi[nam % 12]

nam = int(input("nhap nam: "))

can = tinh_can(nam)
chi = tinh_chi(nam)
print(f"Năm {nam} âm lịch là năm {can} {chi}")