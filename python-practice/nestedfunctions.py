def calculate_square(number):  
    def square(value):   #Outer function with an inner function to calculate square
        return value * value
    return square(number)
result = calculate_square(5)
print(result)

def calculate_numbers(a, b):   
    def calculate_sum():     #Two nested functions to calculate sum and product
        return a + b
    def calculate_product():
        return a * b
    return calculate_sum(), calculate_product()
result = calculate_numbers(10, 5)
print(result)

def format_name(first_name, last_name):    
    def join_names():                     #Inner function to join names and convert to uppercase
        return first_name + " " + last_name
    return join_names().upper()
result = format_name("ajith", "kumar")
print(result)

def check_number(number):   
    def divisible():               #Inner function to check divisibility by 5
        return number % 5 == 0
    return divisible()
result = check_number(25)
print(result)              

def get_message(name):   
    def welcome():           #Inner function to create a welcome message
        return "Welcome " + name
    return welcome()
result = get_message("Ankitha")
print(result)


#Passing functions as arguments
def add(a, b):
    return a + b      
def subtract(a, b):
    return a - b
def calculate(operation, a, b):
    return operation(a, b)
result1 = calculate(add, 10, 5)
result2 = calculate(subtract, 10, 5)
print(result1)
print(result2)
