# Data Types: String, Float, Integer, Boolean, None
# Cannotuse @ in variable names


# type conversion
a = "5"
b = float(a)
print("a = ", type(a), a) # type() prints the data type of the variable
print("b = ", type(b), b)


#basic user input
n1 = int(input("Enter Num1 "))
n2 = int(input("Enter Num2 "))
print("SUM = ", n1+n2);

# f string input
name = input("What's your Name?! ")
print(f"Good morning, {name}!!")
print("method 2: ", name)