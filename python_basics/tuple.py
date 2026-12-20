tup = ("Daksh", 18, "Engineer", 9999999999999) #method 1 to create tuple
num = tuple([1, 2, 3, 4, 5, 6])

print(type(tup))
print(tup)
print(num)

print(tup.index("Daksh"))
print(num.index(2))
print(tup.count("Daksh"))    # countsthe number of occurances


join = tup + num
print(join)

print(len(join))
print(sum(num))
print(max(num))
print(min(num))
print(sorted(num))
print(tup, "\n", num)