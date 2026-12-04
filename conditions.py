age = int(input("Enter your age to vote: "))


if age >= 18:
    print("Valid to vote")

elif(age < 0 ):
    print("AGE Cannot be Negative")

else:
    print("Not valid to vote")