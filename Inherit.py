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


# Multilevel inheritence

class Grandfather:
    def house(self):
        print("Grandfather owns house")

class Father(Grandfather):
    def car(self):
        print("Father owns car")

class Son(Father):
    def hobby(self):
        print("Son has a hobby")

s1 = Son()
s1.house()
s1.car()
s1.hobby()


# Hybrid inheritence

class Person:
    def name(self):
        print("This is a person class")

class Student(Person):
    def student(self):
        print("I am studying")

class Employee:
    def work(self):
        print("I am working")

class workingstudent(Student, Employee):
    def manage(self):
        print("I am managing both work and study")

w1 = workingstudent()
w1.name()
w1.student()
w1.work()
w1.manage()