#obj prop=>instance=>name,marks
#instance method=> grade

class Student:
    student_count=0# increment it according to object 
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        Student.student_count+=1
    def grade(self):
        if 100>=self.marks>=90:
            print("A")
        elif 89>=self.marks>=80:
            print("B")
        elif 79>=self.marks>=70:
            print("C")
        else:
            print("Fail")
    @classmethod
    def total_student(cls):
        return cls.student_count
    @staticmethod
    def result(marks):
        if marks>=70:
            return "Pass"
        else:
            return "Fail"
    def student_info(self):
        print(f"Student name:{self.name}\n marks:{self.marks}\n Status:{self.result(self.marks)}")
a1=Student("Ram",89)
a2=Student("Sina",70)
a1.student_info()
a2.student_info()
# a1.grade()
# a2.grade()
print(f"Total Students are: {Student.total_student()}")
# a1.result(a1.marks)
# a2.result(a2.marks)

