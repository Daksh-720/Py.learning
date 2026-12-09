class Student:
    name = "Daksh"
    age = 20
    grade = "A+"

    @staticmethod
    def greet():
        print("Hello, GG!!")

    #whenever __init__() is used we have to put values while creating object else it returns error
    def __init__(self, name, age, grade):
        print("This is init constructor it automatically calls itself first whenever program is executed")
        self.name = name
        self.age = age
        self.grade = grade

s = Student("Alice", 22, "A")
s.greet()
print(s.name, s.age, s.grade)