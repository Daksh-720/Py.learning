class Mother:
    def show(self):
        print("This is a Mother class")
class Father:
    def show(self):
        print("This is a Father class")

class child(Mother, Father):
    pass

c1 = child()
c1.show()
print(child.__mro__)
print(child.mro())