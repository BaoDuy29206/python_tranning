# with open("data.txt", "w",encoding="utf-8") as f:
#     f.write("Xin chào\n")

# with open("data.txt",encoding="utf-8") as f:
#     noi_dung = f.read()
# print(noi_dung)


import json

try:
    with open("file_khong_co.json", "r") as f:
        data = json.load(f)
except FileNotFoundError:
    print("Lỗi: File JSON này không tồn tại!")