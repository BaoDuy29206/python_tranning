# class Person:
#     def __init__(self, ten):
#         self.ten=ten
#     def gioi_thieu(self): return f"Tôi là {self.ten}"
# class Teacher(Person):
#         def gioi_thieu(self):
#             return f"GV{self.ten}"
        
# print(Teacher("Lan").gioi_thieu())

import json

data = [
    {"id": "SV01", "name": "Duy", "courses": [{"id": "SV02", "Kiệt": "Python"}]}
]

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

with open("data.json", "r", encoding="utf-8") as f:
    print(json.load(f))