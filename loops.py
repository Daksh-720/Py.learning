# i = 1
# while (i<5):
#     print(i)
#     i+=1

# j=0
# l = ["hi", "this", "is", "list"]
# while(j<len(l)):
#     print(l[j])
#     j+=1


# #for-loops

# for k in range(len(l)):
#     print("for-loop: ", l[k])

# for f in l:
#     print("Not in range: ", f)


# #for-else
# for j in range(0, 100, 2):
#     if j==50:
#         continue

#     print("EVE nums: ", j)

#     if j==96:
#         break
# else:
#     print("This is else block")





#Table-loop
n = int(input("Enter table number: "))
for t in range(1, 11):
    print(n, "x", t, "=", n*t)


#sum-natural nums
sum = 0
for z in range(0, n):
    sum +=z
print("sum is: ", sum)

#prime-or-not
y = 2
while(y<n):
    if(n%y==0):
        print("Not prime")
        break
        y+=1
    else:
        print("Its prime")
        break