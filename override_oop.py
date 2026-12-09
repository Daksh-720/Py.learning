class Animal:
    def sound(self):
        print("Animal makes Sound!")

class Dog(Animal):
    def sound(self):
        super().sound()    #super automatically calls parent class methods when child class method is run
        print("Dog Barks!")


a1 = Animal()
d1 = Dog()

a1.sound()
d1.sound()