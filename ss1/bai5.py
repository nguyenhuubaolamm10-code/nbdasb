#Thông tin cá nhân

#patient_name
#Ý nghĩa: Họ và tên bệnh nhân
#Kiểu nhập ban đầu: str

#patient_id
#Ý nghĩa: Mã bệnh nhân
#Kiểu nhập ban đầu: str

# patient_age
# Ý nghĩa: Tuổi bệnh nhân
# Nhập từ bàn phím → ban đầu là str
# Sau đó ép thành int

# Chỉ số sinh hiệu

# body_temperature
# Ý nghĩa: Nhiệt độ cơ thể
# Ban đầu là str
# Ép kiểu → float

# heart_rate
# Ý nghĩa: Nhịp tim
# Ban đầu là str
# Ép kiểu → int

# body_weight
# Ý nghĩa: Cân nặng
# Ban đầu là str
# Ép kiểu → float

# blood_pressure
# Ý nghĩa: Huyết áp
# Giữ nguyên str

name = input("Nhạp họ và tên : ")
patient_code = input("Nhập mã bệnh nhân :")
temperature = float(input("Nhâp nhiệt độ : "))
heart_rate = int(input("Nhập nhịp tim : "))
weight = float(input("Nhập cân nặng : "))



print(" ---    PHIẾU BỆNH NHÂN ---")
print(f"Tên : {name}")
print(f"Mã bệnh nhân : {patient_code} ")
print(f"Nhiệt độ : {temperature}")
print(f"Nhịp tim : {heart_rate}")
print(f"Cân nặng : {weight}")