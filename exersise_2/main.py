 # main.py
from exersise_2.data import my_list, my_tuple
from exersise_2.service import xu_ly_danh_sach, chia_so

# 1. Sửa lỗi: Truyền my_list vào hàm
xu_ly_danh_sach(my_list)

print("Sau khi xử lý toàn bộ:")
print("List:", my_list)
print("Tuple:", my_tuple)

print("-" * 30)

# 2. Thêm ý mới: Test lỗi chia cho 0
print("Thử nghiệm chia cho 0:")
chia_so(10, 0)