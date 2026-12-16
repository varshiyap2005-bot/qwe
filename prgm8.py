print("\t\t FILE OPERATIONS\n")
with open("Sample.txt","w")as file:
    file.write("This is a new file\n")
    file.write("it contains text")

with open("Sample.txt","r") as file:
    contents=file.read()
    print("\n Contents in the file:")
    print(contents)

with open("Sample.txt","a")as file:
    file.write("\nAppending some more text in the file ")
    
with open("Sample.txt","r")as file:
    updated_contents=file.read()
    print(" Appended Contents in the file:")
    print(updated_contents)

    
