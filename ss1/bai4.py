#Input:
# patient_id la str
# body_temperature tu str ep thanh float
# heart_rate tu str ep thanh int
#
# Output:
# In thong tin benh nhan
# In type() de kiem tra kieu du lieu
#
# Giai phap 1:
# Nhap truoc, ep kieu sau
# De debug, on dinh
#
# Giai phap 2:
# Ep truc tiep khi nhap
# Ngan gon hon
#
# Lua chon:
# Chon giai phap 1 vi de bao tri va phu hop moi truong benh vien

patient_id = input("Nhập mã bệnh nhân: ")
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): "))

print("\n========== THÔNG TIN BỆNH NHÂN ==========")
print("Mã bệnh nhân:", patient_id)

print("Nhiệt độ cơ thể:", temperature, "°C")
print("Kiểu dữ liệu:", type(temperature))

print("Nhịp tim:", heart_rate, "nhịp/phút")
print("Kiểu dữ liệu:", type(heart_rate))

print("========================================")
print("Xác nhận: Dữ liệu đã được chuẩn hóa thành công!")
