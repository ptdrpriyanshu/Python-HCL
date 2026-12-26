
# function_name = lambda parameter: expression
passed=lambda m:m>=40
print(passed(50))

ram=lambda m:m>=10
print(ram(5))

marks = [30, 50, 80, 25, 40, 90]

passed = lambda m: m >= 40

for mark in marks:
    if passed(mark):
        print(mark)


    class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

student=[
    Student("priyanshu",90),
    Student("tony",80),
    Student("john",70),
    Student("strve",60),
    Student("Steave",50),
    Student("steve",40)
]
def print_student(student):
    print("Name:",student.name,"Marks:",student.marks)

for student in student:
    print_student(student)


students=[s for s in student if s.marks>=60];

students=list[filter(lambda s:s.marks>=40,studends)]
students.sort(key=lambda s:s.marks,reverse=True)

isTopper = lambda s: s.marks >= 85

isFemale = lambda s: s.gender == "Female"

result = lambda s: isTopper(s) and isFemale(s)

for s in students:
    if result(s):
        print(s.name)