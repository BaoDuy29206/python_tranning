
from typing import List

def xu_ly_danh_sach(danh_sach: List[str]) -> None:
    try:
        danh_sach.sort()
        danh_sach.append("khánh")
        danh_sach.insert(2, "thoa")
        danh_sach.extend(["hằng", "thư"])
        print("Xử lý thành công!")
        
    except Exception as e:
        print(f"Có lỗi xảy ra khi xử lý danh sách: {e}")

def chia_so(a: float, b: float) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        print("Lỗi: Không thể chia cho số 0!")
        return None