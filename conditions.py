# age = int(input("Enter your age to vote: "))


# if age >= 18:
#     print("Valid to vote")

# elif(age < 0 ):
#     print("AGE Cannot be Negative")

# else:
#     print("Not valid to vote")


# #Greatest of 4 numbers!!
# n1 = int(input("Enter 1st number: "))
# n2 = int(input("Enter 2nd number: "))
# n3 = int(input("Enter 3rd number: "))
# n4 = int(input("Enter 4th number: "))

# if (n1 > n2 and n1 > n3 and n1 >n4):
#     result = n1
# elif(n2 > n1 and n2 > n3 and n2>n4):
#     result = n2
# elif(n3 > n1 and n3 > n2 and n3>n4):
#     result = n3
# else:
#     result = n4

# print("The greatest number of 4 is: ", result)



# #Perscent check

# m1 = int(input("Enter sub1 marks: "))
# m2 = int(input("Enter sub2 marks: "))
# m3 = int(input("Enter sub3 marks: "))

# mark_ch = (100 * (m1 + m2 + m3))/300

# if(mark_ch >= 40 and m1 >= 33 and m2 >= 33 and m3 >= 33):
#     print("Pass")
# else:
#     print("Fail")


#text-check
t1 = "Make a lot of money"
t2 = "buy now"
t3 = "subscribe this"
t4 = "click this"
check = input("Enter text: ")
if(t1 in check or t2 in check or t3 in check or t4 in check):
    print("INPUT-CHECKED: spam")
else:
    print("UNCHECKED: not spam")
