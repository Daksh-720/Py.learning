name = "Trippy"
print(name[1:3])   #this counts from index 1 upto 3 not completely 3
name2 = "Does"
print(name+name2) #this concatenates 2 strings we can also print via comma but that adds space between strings this doesn't



print(name * 3) #this repeats string
print(len(name)) #this prints the length of the string
print(name[::-1]) #this reverses the string
print("r" in  name) #this checks if the character or word is present in variable or not n returns bool value
print("o" in name)



sent = "my name is trippy code"
print(sent.title())            #capitalises first letter of each word
print(sent.capitalize())       #capitalises first letter of the string
print(sent.upper())            #capitalises every letter to uppercase
print(sent.count("p"))         #counts the number of occurrences of the character "p" in the string
print(sent.split())            #splits the string into a list of words
print(sent.strip())            #removes the leading and trailing whitespaces from the string
print(sent.isalpha())          #checks if the string contains only alphabetic characters and returns a boolean value
print(sent.isdigit())          #checks if the string contains only digits and returns a boolean value
print(sent.isspace())          #checks if the string contains only whitespace characters and returns a boolean value
print(sent.replace("trippy", "Trippy"))  #replaces the first occurrence of "trippy" with "Trippy" in the string
