stuff = ["mango", "avacado", 5, 99.999, False]

print(stuff[0])
print(stuff)
stuff[0] = "litchi"
print(stuff)

stuff.append("264")
print(stuff)

stuff.insert(1, "inserted")
print(stuff)

stuff.extend(["apple", "orange"])
print(stuff)

stuff.remove("inserted")
print(stuff)

stuff.pop(1)
print(stuff)

stuff.sort(key=str)
print(stuff)

stuff.reverse()
print(stuff)

print(stuff.count("mango"))

print(stuff.index("litchi"))

dupli_stuff = stuff.copy()
dupli_stuff.append(265)
print(dupli_stuff)

