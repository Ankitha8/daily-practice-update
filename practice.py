file = open("3.txt","w")
data = file.write("hi\nit's tuesday\nhave a great day!")
file.close()

file = open("3.txt","r")
data = file.read()
print(data)
file.close()

file = open("3.txt","w")
data = file.writelines("arav says hi\nrhea\nabha\nsourav\nrohit")
file.close()

file = open("3.txt","r")
data = file.readlines()
count = len(data)
print("total lines is",count)

file = open("3.txt","r")
data = file.read()
words = data.split()
count = len(words)
print("total lines is",count)
file.close()

file = open("3.txt","r")
data = file.read()
content = len(data)
print("total lines is",content)
file.close()

file = open("3.txt","a")
data = file.write("\ni am doing python program")
file.close()

file = open("3.txt","r")
data = file.read()
convert = data.lower()
word = convert.split()
target_word = input("Enter the word to count: ").lower()
count = word.count(target_word)
print(f"The word '{target_word}' occurs {count} times.")
file.close()

file = open("3.txt","r")
data = file.read()
word = data.split()
largest = max(word, key=len)
print("largest is:",largest)
file.close()

file = open("3.txt","r")
data = file.read()
word = data.split()
shortest = min(word, key=len)
print("shortest is:",shortest)
file.close()

file = open("3.txt","r")
data = file.read()
convert = data.lower()
words = convert.split()
word_count = {}
for word in words:
    if word in word_count:
        word_count[word] = word_count[word] + 1
    else:
        word_count[word] = 1
for word, count in word_count.items():
    print(f"{word}: {count}")
file.close()

file = open("sample.txt","r")
data = file.read()
file1 = open("sample1.txt","a")
data1 = file1.write(data)
file.close()
file1.close()

file = open("3.txt","r")
data = file.readline()
for i in range(5):
    line = file.readline()
    print(line, end="")
file.close()

file = open("3.txt","r")
data = file.read()
words = data.split()
word = input("enter the word")
if word in words:
    print(f"yes,'{word}'exists")
else:
    print(f"no")
file.close()

file = open("3.txt","r")
data = file.read()
word = data.lower()
count = 0
for i in word:
    if i in "aeiou":
        count = count + 1
print("vowels present:",count)
file.close()

with open("3.txt", "r") as file:
    lines = file.readlines()  # Read all lines and store them in a list
new_lines = []  # Create an empty list to store non-blank lines
for line in lines:  # Loop through each line
    if line.strip():  # Check whether the line has any content
        new_lines.append(line)  # Add non-blank lines to the list

with open("3.txt", "w") as file:
    file.writelines(new_lines)  # Write only non-blank lines into the file
print("Blank lines removed successfully")
word = input("Enter the word to search: ")  # Get word from user

with open("3.txt", "r") as file:
    for line_number, line in enumerate(file, start=1):# Read each line and get its line number
        if word.lower() in line.lower():
            # Check whether the word exists in the line (case-insensitive)
            print("Word found in line:", line_number)
            print("Line content:", line)

with open("3.txt", "r") as file:
    data = file.read()  # Read the entire file content
old_word = input("Enter the word to replace: ")
new_word = input("Enter the new word: ")
data = data.replace(old_word, new_word)
# Replace old word with new word in the content

with open("data.txt", "w") as file:
    file.write(data)  # Write the updated content into the same file
print("Word replaced successfully")
with open("data.txt", "r") as file:
    data = file.read()  # Read the entire file
words = data.lower().split()  # Convert to lowercase and split into words

word_count = {}  # Create an empty dictionary

for word in words:  # Loop through every word

    if word in word_count:
        word_count[word] += 1  # Increase count if word already exists

    else:
        word_count[word] = 1  # Add word with count 1 if it is new

most_common = max(word_count, key=word_count.get)
# Find the word having the highest frequency

print("Most frequent word:", most_common)
print("Frequency:", word_count[most_common])

with open("1.txt", "r") as file:
    numbers = file.readlines()  # Read all numbers into a list

even = []  # Empty list for even numbers
odd = []   # Empty list for odd numbers

for num in numbers:  # Loop through each number

    num = int(num)  # Convert string into integer

    if num % 2 == 0:  # Check whether number is divisible by 2
        even.append(str(num) + "\n")  # Add even number to list

    else:
        odd.append(str(num) + "\n")  # Add odd number to list

with open("even.txt", "w") as file:
    file.writelines(even)  # Write even numbers into even.txt

with open("odd.txt", "w") as file:
    file.writelines(odd)  # Write odd numbers into odd.txt

print("Numbers separated successfully")