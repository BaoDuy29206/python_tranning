


print("=========================================")
print("               BÀI TẬP 1                 ")
print("=========================================")
print("    1. Biến & Kiểu dữ liệu               ")
print("    2. Tính chỉ số BMI                   ")
print("    3. Đổi tiền VND -> USD               ") 
print("=========================================")

chon = input("Nhập số (1-3) để chọn bài bạn muốn chạy: ")
print("-" * 41)

if chon == "1":
    print("--- BẠN ĐÃ CHỌN: BIẾN & KIỂU DỮ LIỆU ---")
    name = "Duy"
    age = 20
    height = 1.72
    is_student = True

    print(f"Tên: {name} ")
    print(f"Tuổi: {age} ")
    print(f"Chiều cao: {height} ")
    print(f"Sinh viên: {is_student}")
    

elif chon == "2":
    print("--- BẠN ĐÃ CHỌN:  TÍNH BMI ---")
    name = input("Nhập tên của bạn: ")
    weight = float(input("Nhập cân nặng (kg): "))
    height = float(input("Nhập chiều cao (m): "))
    
    bmi = weight / (height * height)
    print(f"Chào {name}, BMI của bạn là {bmi:.1f}")

elif chon == "3":
    print("--- BẠN ĐÃ CHỌN: BỘ ĐỔI TIỀN VND SANG USD ---")
    vnd = float(input("Nhập số tiền VND muốn đổi: "))
    ty_gia = 25000
    usd = vnd / ty_gia
    print(f"Số tiền {vnd:,.0f} VND đổi được thành: {usd:,.2f} USD")

else:
    print(" Lựa chọn không hợp lệ! Vui lòng chỉ nhập số từ 1 đến 3.")

print("-" * 41)
print("Chương trình kết thúc. Cảm ơn bạn!")