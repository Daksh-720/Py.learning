stud = {
    "name": "Daksh",
    "age": 18
}

print(stud, type(stud))
print(stud["name"])
print(stud.items())


stud.update({"city": "Mumbai"})
print(stud)

print(stud.keys())
print(stud.values())

dupli_stud = stud.copy()
print(dupli_stud)

print(dupli_stud.pop("city"), dupli_stud)
print(dupli_stud.popitem(), dupli_stud)

print(dupli_stud.clear())