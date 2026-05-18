# 1. Phân tích lỗi
    # Dò luồng thực thi
        # nhập tên, tuổi, triệu chứng bệnh lần lượt lưu vào biến name_patient, age, symptom và ép kiểu age về int
        # khi in ra thay vì in ra tên thì lại in ra triệu chứng, tuổi thì in ra tên, còn triệu chứng lại in ra tuổi
    # Giải thích: do gán nhàm biến in ra 
    # Nguyên nhân gây lỗi logic: trong print gán nhầm vị trí biến in ra
# 2. sửa lỗi
print('--- Hệ thống tiếp nhận bệnh nhân ---')
name_patient = input('Nhập tên bệnh nhân: ')   
age = int(input('Mời bạn nhập tuổi: '))        
symptom = input('Mời bạn nhập triệu chứng bênh: ') 

print('--- phiếu khám bệnh ---')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)
