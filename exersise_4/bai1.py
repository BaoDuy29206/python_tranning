# class Student : 
#     def __init__(self, ten, diem):
#         self.ten = ten
#         self.diem = diem

#     def xep_loai(self):   return "Giỏi" if self.diem >=8 else "Đạt"
# sv = Student("Duy", 8.5 )
# print(sv.ten, sv.xep_loai())

class Course:
    def __init__(self, id, name):
        self.id = id
        self.name = name

class Student:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.courses = []

    def enroll(self, course):
        if isinstance(course, Course):
            self.courses.append(course)