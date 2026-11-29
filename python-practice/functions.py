def say_hello():             #Basic function – defines a function that prints a fixed message and calls it 3 times
    print("Hello, Python learner!")

say_hello()
say_hello()
say_hello()

def greet(name):      #Function with one parameter – takes a name and greets that person
    print(f"Hello, {name}!")
greet("Ankitha")
greet("Friend")

def add_three(a, b, c): #Function with multiple parameters – adds three numbers and prints the sum
    print(a + b + c)
add_three(10,20,30)

def multiply(x, y): #Function with return – multiplies two numbers and returns the result (so we can reuse it)
    return x * y
result = multiply(5, 10)
print(result)
print(result * 2)

def square_print(n): #Shows difference between print and return
     print(n * n)
def square_return(n):
    return n * n
square_print(6)
result = square_return(6)
print(result)

def welcome(name="Guest"): #Default parameter – if no name is given, it uses "Guest"
    print(f"Welcome,{name}!")
welcome()
welcome("Ankitha")

def calculate_bill(amount, tax=18): #Default parameter with calculation – tax is 18 by default, but can be changed
    final_amount = amount + (amount * tax / 100)
    return final_amount
print(calculate_bill(1000))
print(calculate_bill(1000, 5))

def student_info(name, age, city): #Keyword arguments – we can pass values by name (order doesn’t matter)
     print(f"Name: {name}, Age: {age}, City: {city}")
student_info("Ravi", age=34, city="Hyderabad")

def calculate_total(maths, science, english, bonus=0): #Combination of everything – non-default + default parameter + return + keyword arguments
      return maths + science + english + bonus
print(calculate_total(80, 90, 85))          
print(calculate_total(80, 90, 85, 10))       
print(calculate_total(maths=70, science=75, english=80, bonus=5)) 