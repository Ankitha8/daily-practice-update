def calculate():
    return 25

print(calculate())
def calculate():
    print(25)

result = calculate()
print(result)
def demo():
    return "First"
    return "Second"

print(demo())
def check(number):
    if number > 10:
        return "Large"

    return "Small"

print(check(15))
print(check(5))

def calculate(a, b):
    return a + b, a * b

result = calculate(4, 6)
print(result)

def calculate(a, b):
    return a + b, a * b

total, product = calculate(3, 5)
print(total)
print(product)

def outer():
    def inner():
        print("Inside inner")

    print("Inside outer")
    inner()

outer()

def outer():
    def inner():
        return 100

    return inner
result = outer()
print(result())

def greet():
    print("Hello")
def execute(function):
    function()
execute(greet)

def add(a, b):
    return a + b

def perform(function, x, y):
    return function(x, y)

print(perform(add, 10, 20))

def first():
    return 5

def second(function):
    return function() * 3

print(second(first))

def outer():
    def inner():
        return "Python"

    return inner()

print(outer()) 

def multiply(a,b):
      return a * b
result = multiply(2,3)
print(result)

def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False
print(is_even(10))
print(is_even(7))

def get_min_max(numbers):
    return min(numbers), max(numbers)

print(get_min_max([1, 2, 3, 4]))

def calculate(a, b):
    total =  a + b
    product = a * b
    difference =  a - b
    quotient = a // b
    return total, difference, product, quotient
result = calculate(7, 2)
print(result)
    
def get_student():
    student = {
        "name": "Ankitha",
        "age": 24,
        "course": "Python"
    }
    return student
result = get_student()
print(result)

def count_vowels(text):
    count = 0
    for char in text:
        if char in "aeiou":
            count = count + 1

    return count
result = count_vowels("ankitha")
print(result)

def get_positive_numbers(numbers):
    positive_list = []
    for num in numbers:
        if num > 0:
            positive_list.append(num)
    return positive_list
print(get_positive_numbers([3, -1, 0, 7, -5, 2]))

def factorial(n):
    fact = 1
    # Multiply numbers from 1 to n
    for i in range(1, n + 1):
        fact = fact * i
    return fact
# Calling the function
print(factorial(5))

def check_prime(n):
    # Prime numbers must be greater than 1
    if n <= 1:
        return False
    # Check whether the number is divisible
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
# Calling the function
print(check_prime(7))

def simple_interest(p, r=5, t=2):
    return (p * r * t) / 100
print(simple_interest(10000))

def student_details(**kwargs):
    # Display student details
    for key, value in kwargs.items():
        print(key, ":", value)
# Calling the function
student_details(name="Ankitha", age=24, course="Python")

def calculate(a, b):
    # Perform four mathematical operations
    add = a + b
    sub = a - b
    mul = a * b
    div = a / b
    return add, sub, mul, div
# Calling the function
result = calculate(20, 10)
print(result)

def check_palindrome(text):
    # Reverse the string and compare
    if text == text[::-1]:
        return "Palindrome"
    else:
        return "Not Palindrome"
# Calling the function
print(check_palindrome("madam"))

def factorial(n):
    # Base condition
    if n == 0 or n == 1:
        return 1
    # Function calls itself
    return n * factorial(n - 1)
# Calling the function
print(factorial(5))

def list_sum(numbers):
    return sum(numbers)
print(list_sum([10, 20, 30, 40]))