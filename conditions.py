age = int(input("Enter your age to vote: "))


if age >= 18:
    print("Valid to vote")

elif(age < 0 ):
    print("AGE Cannot be Negative")

else:
    print("Not valid to vote")


#Greatest of 4 numbers!!
n1 = int(input("Enter 1st number: "))
n2 = int(input("Enter 2nd number: "))
n3 = int(input("Enter 3rd number: "))
n4 = int(input("Enter 4th number: "))

if (n1 > n2 and n1 > n3 and n1 >n4):
    result = n1
elif(n2 > n1 and n2 > n3 and n2>n4):
    result = n2
elif(n3 > n1 and n3 > n2 and n3>n4):
    result = n3
else:
    result = n4

print("The greatest number of 4 is: ", result)