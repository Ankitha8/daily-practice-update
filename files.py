#Create a file and write text into it
with open("sample.txt", "w") as file:
    file.write("Welcome to Python")

print("File created successfully")
#Read the content from sample.txt and print it.
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)
#Write multiple lines into a file
with open("student.txt", "w") as file:
    file.write("Name: Ankitha\n")
    file.write("Age: 24\n")
    file.write("City: Bangalore\n")
#Append content to an existing file
with open("student.txt", "a") as file:
    file.write("Course: Python\n")
#Read only the first 5 characters
with open("sample.txt", "r") as file:
    content = file.read(5)
    print(content)
#Read one line using readline()
with open("details.txt", "r") as file:
    line = file.readline()
    print(line)
#Read all lines using readlines()
with open("details.txt", "r") as file:
    lines = file.readlines()
    print(lines)
#Append new content to an existing file
with open("details.txt", "a") as file:
    file.write("I am practising file handling\n")
#Count the number of lines in a file
count = 0
with open("details.txt", "r") as file:
    for line in file:
        count = count + 1

print("Total lines:", count)
#Count the number of words in a file
with open("details.txt", "r") as file:
    content = file.read()
    words = content.split()

print("Total words:", len(words))
#Count the number of characters in a file
with open("details.txt", "r") as file:
    content = file.read()
print("Total characters:", len(content))