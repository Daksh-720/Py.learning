# st = "Written in created file"      #this is a text to be written in file mentioned below
# f = open("myfile.txt", "w")         #through this we create file named myfile.txt and open it in write to write the text
# f.write(st)                         #this is the command that writes the text after creating
# f.close()                           #this is to close the file after operation completed



#file operations
f = open("myfile.txt", "r")
# print("File read: ", f.read())

lines = f.readlines()
print("file in list: ", lines, type(lines))
f.close()