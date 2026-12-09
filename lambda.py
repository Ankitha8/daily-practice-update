greet = lambda: "Hello" #Lambda with no arguments
print(greet())

double = lambda x: x * 2 #Lambda with one argument
print(double(5))

add = lambda a, b: a + b #Lambda with two arguments
print(add(10, 20))

calculate = lambda a, b, c: a + b + c #Lambda with multiple arguments
print(calculate(10, 20, 30))

check = lambda x: "Even" if x % 2 == 0 else "Odd" #Lambda With Conditional Statements
print(check(10))
print(check(7))

largest = lambda a, b: a if a > b else b
print(largest(10, 20))
#Lambda With Built-in Functions
numbers = [1, 2, 3, 4, 5]    #Lambda with map()
result = map(lambda x: x * 2, numbers)
print(list(result))

numbers = [1, 2, 3, 4, 5, 6] #Lambda with filter()
result = filter(lambda x: x % 2 == 0, numbers)
print(list(result))

students = [("Amit", 80), ("Ravi", 60), ("John", 90)] #Lambda with sorted()
result = sorted(students, key=lambda x: x[1])
print(result)

#we should use lambda when:
#You need a short function,You need a temporary function.
#You are using map(),You are using filter().
#You are sorting data using sorted(),You need a short callback function.
#You need to pass a function as an argument.

#Avoid lambda when:
#The logic is complicated,You need multiple statements,You need loops.
#The function needs extensive error handling.
#A normal function would make the code easier to understand.