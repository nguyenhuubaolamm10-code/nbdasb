# 1. Input
# Chương trình yêu cầu người dùng nhập 3 dòng:

# Họ và tên bệnh nhân → kiểu string

# Mã bệnh án → kiểu string

# Khoa/Phòng khám chỉ định → kiểu string

# 2. Output
# In ra Phiếu khám bệnh điện tử theo mẫu:
# Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển ti: [Khoa/Phòng khám]

# Giải pháp
# Bước 1: In lời chào hệ thống.

# Bước 2: Dùng input() để nhập 3 thông tin.

# Bước 3: Tạo chuỗi phiếu khám bằng cách ghép các dòng văn bản.

# Bước 4: In phiếu ra màn hình.

# Thiết kế thuật toán
# Hiển thị tiêu đề hệ thống.

# Nhập họ tên bệnh nhân.

# Nhập mã bệnh án.

# Nhập khoa/phòng khám chỉ định.

# In dòng tiêu đề của phiếu khám.

# In thông tin bệnh nhân theo đúng định dạng.

# In thông báo “Tiếp nhận thành công”.

# In dòng kết thúc phiếu.

# Kết thúc chương trình.

print("--- NHẬP VÀO HỒ SƠ BỆNH NHÂN ---")
name = input("Nhập tên bệnh nhân : ")
code = input("Nhập mã bệnh án : ")
department = input("Nhập khoa/phòng khám chỉ định : ")

print("--- PHIẾU KHÁM BỆNH ĐIỆN TỬ --- ")
print(f"Bệnh nhân : {name} - Mã BA : {code} - Chuyển đến : {department}")
print("Tiếp nhận thành công")