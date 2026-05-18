print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ')
name_patient = input ( 'Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bênh: ')

print(' -- PHIẾU KHÁM BỆNH --- ')
print ('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print ('Triệu chứng:', symptom)

# Nhãn và biến không khớp nhau:

# Dòng print('Tên bệnh nhân:', symptom) → lẽ ra phải in name_patient.

# Dòng print('Tuổi:', name_patient) → lẽ ra phải in age.

# Dòng print('Triệu chứng:', age) → lẽ ra phải in symptom