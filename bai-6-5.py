'''
Docstring for bai-6-5
Viết chương trình tìm kiểm các từ trong chuỗi văn bản sau là kiểu số nguyên và thực hiện
tính tổng các giá trị số nguyên đó
Python 1.0 đã được ra mắt vào năm 1994 với các hàm mới để dễ dàng xử lý danh sách dữ liệu, chẳng hạn như ánh xạ, lọc
và lược bỏ.
Python 2.0 đã được ra mắt vào ngày 16 tháng 10 năm 2000, với các tính năng hữu ích mới cho lập trình viên, chẳng hạn
như hỗ trợ ký tự Unicode và cách xử lý chi tiết một danh sách nhanh chóng hơn.
Python 3.0 đã được ra mắt vào ngày 3 tháng 12 năm 2008. Phiên bản này bao gồm các tính năng như hàm in và hỗ trợ
nhiều hơn cho việc phân chia số và xử lý lỗi.
Cho sẵn dữ liệu cung cấp
Xuất:
Đếm số lượng từ là số nguyên
Tính tổng các giá trị số nguyên tìm được
'''


van_ban = '''Python 1.0 đã được ra mắt vào năm 1994 với các hàm mới để dễ dàng xử lý danh sách dữ liệu, chẳng hạn như ánh xạ, lọc
và lược bỏ.
Python 2.0 đã được ra mắt vào ngày 16 tháng 10 năm 2000, với các tính năng hữu ích mới cho lập trình viên, chẳng hạn
như hỗ trợ ký tự Unicode và cách xử lý chi tiết một danh sách nhanh chóng hơn.
Python 3.0 đã được ra mắt vào ngày 3 tháng 12 năm 2008. Phiên bản này bao gồm các tính năng như hàm in và hỗ trợ
nhiều hơn cho việc phân chia số và xử lý lỗi '''
print(van_ban)

ds_tu = van_ban.split()
ds_so_nguyen = []

for tu in ds_tu:
    if tu.isdigit():
        ds_so_nguyen.append(int(tu))

# Xuất kết quả
print("Số lượng từ là số nguyên:", len(ds_so_nguyen))
print("Tổng các giá trị số nguyên:", sum(ds_so_nguyen))