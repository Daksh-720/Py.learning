class Student:
    name = "Daksh"
    age = 18
    grade = "A+"

    def printdetails(self):
        print(f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}")

    @staticmethod
    def greet():
        print("Hello, Good Morning!\n")

D = Student()
D.greet()
print(D.name, D.age, D.grade)
D.printdetails()
