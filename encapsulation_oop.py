'''
Types of access in Python
Python commonly uses three naming conventions:
Type	Syntax	Meaning
Public	name	Accessible from anywhere
Protected	_name	Intended for internal use and subclasses
Private	__name	Name-mangled to discourage direct access
'''



#public access
class Student:
    def __init__(self):
        self.marks = 100  # public attribute

#protected access
class Student2:
    def __init__(self):
        self._marks2 = 99 # protected attribute

#private access
class Student3:
    def __init__(self):
        self.__marks3 = 100 # private attribute
    
    def set_marks(self, marks3):
        self.__marks3 = marks3
    
    def get_marks(self):
        return self.__marks3

s1 = Student()
s2 = Student2()
s3 = Student3()

print(s1.marks)  # Accessible from anywhere
print(s2._marks2)  # Accessible, but intended for internal use
print(s3.get_marks())  # Accessible through a method

