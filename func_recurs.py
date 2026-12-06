def add(a, b):
    print("Add: ", a+b)
def sub(a, b):
    print("Sub: ", a-b)
def mul(a, b):
    print("Mul: ", a*b)
def div(a, b):
    print("Div: ", a/b)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("1. Add\n2. Sub\n3. Mul\n4. Div")

while True:
    case = int(input("Enter case number: "))

    match case:
        case 1:
            add(a, b)
        case 2:
            sub(a, b)
        case 3:
            mul(a, b)
        case 4:
            div(a, b)
            break
        case _:
            print("Invalid input try again")
print("Basic calculation is completed")


#example of recursion
def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
print(fact(5))