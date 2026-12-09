file = open("sample.txt","r")
data = file.read()
print(data)
file.close()

file = open("1.txt","r")
data = file.readline()
print(data)
data = file.readline()
print(data)
data = file.readline()
print(data)
file.close()

file = open("sample.txt","r")
data = file.readlines()
print(data)
file.close()

file = open("sample.txt", "a")
file.write("\nWelcome to Python")
file.close()

with open("1.txt", "r") as file:
    data = file.read()
    print(data)

file = open("sample1.txt", "w")
lines = ["Apple\n", "Banana\n", "Mango\n", "Orange\n"]
file.writelines(lines)
file.close()

file = open("1.txt", "w")
fruits = ("Apple\n", "Mango\n", "Grapes\n")
file.writelines(lines)
file.close()

file = open("1.txt","w")
file.write("Hello Python")
file.write("\nHello Python\ngood day\n")
file.write("Bye")
file.close()

with open("1.txt", "a") as file:
    fruits = ("Apple\n", "Mango\n", "Grapes\n")
    file.writelines(lines)
    file.close()

with open("2.txt", "w") as file:
    file.writelines("Today is a Tuesday!\n" "It's a good day\n")

file = open("2.txt","r")
data = file.read()
words = data.split()
print("Total words:", len(words))
file.close()

file = open("1.txt","r")
data = file.read()
words = data.lower().split()
count = words.count("python")
print("Python occurred:", count)
file.close()