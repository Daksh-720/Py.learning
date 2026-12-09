class Animal:
    def eat(self):
        print("This is Parent class")


class Dog(Animal):
    def bark(self):
        print("This is child class")

d1 = Dog()
d1.eat()
d1.bark()





# Multiple inheritence

class Father:
    def skills(self):
        print("This is a Father class")

class Mother:
    def talent(self):
        print("This is a Mother class")

class child(Father, Mother):
    def hobbies(self):
        print("This is a child class")

c1 = child()
c1.skills()
c1.talent()
c1.hobbies()
