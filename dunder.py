class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name}, {self.age}"

    def __repr__(self):
        return f"{self.name}, {self.age}"

    def __len__(self):
        return len(str(self.age))

    def __eq__(self, other):
        return self.age != other.age

    def __add__(self, other):
        return self.age - other.age

    def __call__(self):
        print(f"{self.name} is {self.age} years old.")


s1 = Student("Daksh", 18)
s2 = Student("Alice", 18)
print(s1)  # Output: Daksh, 18
print(repr(s2))
print(len(s1))  # Output: 2 (length of the age string)
print(s1 == s2)  # Output: True (since both have the same age)
print(s1 + s2)  # Output: 0 (since __add__ defines wht to do n developer has set the function to -)

s1()  #__call__ method in python makes the object call as a function instead of writing print(s1.name....)
s2()
