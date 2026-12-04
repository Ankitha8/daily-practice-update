#Create a simple decorator that prints a message before calling a function.
def my_decorator(func):                 # Creates a decorator that accepts another function
    def wrapper():                      # Defines an inner function
        print("Before function")        # Prints this message before the original function runs
        func()                          # Calls the original function
    return wrapper                      # Returns the wrapper function

@my_decorator                           # Passes greet function to my_decorator
def greet():                            # Defines the original function
    print("Hello!")                     # Prints Hello!

greet()                                 # Calls the decorated greet function                      

#Create a decorator that prints a message before and after function execution.
def my_decorator(func):                 # Decorator accepts the original function
    def wrapper():                      # Inner function that adds extra behaviour
        print("Starting")               # Executes before the original function
        func()                          # Calls the original function
        print("Ending")                 # Executes after the original function
    return wrapper                      # Returns the wrapper function

@my_decorator                           # Applies the decorator to greet
def greet():                            # Defines the original function
    print("Welcome!")                   # Original function's task

greet()                                 # Calls the decorated function

#Create a decorator that works with functions having arguments.
def my_decorator(func):                 # Accepts the original function
    def wrapper(a, b):                  # Accepts two arguments
        print("Adding two numbers")     # Prints a message before addition
        func(a, b)                      # Passes a and b to the original function
    return wrapper                      # Returns the wrapper function

@my_decorator                           # Applies decorator to add
def add(a, b):                          # Function accepts two numbers
    print(a + b)                        # Adds and prints the numbers

add(10, 20)                             # Calls add with 10 and 20

#Create a decorator using *args and **kwargs.
def my_decorator(func):                 # Accepts the original function
    def wrapper(*args, **kwargs):       # Accepts any number of positional and keyword arguments
        print("Function is running")    # Prints a message before calling the function
        result = func(*args, **kwargs)  # Calls original function and stores its result
        return result                   # Returns the result to the caller
    return wrapper                      # Returns the wrapper function
@my_decorator                           # Applies decorator to multiply
def multiply(a, b):                     # Defines a function with two arguments
    return a * b                        # Multiplies a and b and returns the answer
print(multiply(5, 4))                   # Calls function and prints its returned result

#Create a decorator that returns the result of a function.
def my_decorator(func):                 # Creates a decorator that accepts a function
    def wrapper(*args, **kwargs):       # Accepts any positional and keyword arguments
        print("Calculating result")     # Prints a message before calculation
        result = func(*args, **kwargs)  # Executes original function and stores its result
        return result                   # Sends the result back to the caller
    return wrapper                      # Returns the wrapper function

@my_decorator                           # Applies decorator to multiply
def multiply(a, b):                     # Defines multiplication function
    return a * b                        # Returns multiplication result

answer = multiply(6, 5)                 # Calls decorated function and stores returned value
print(answer)                           # Prints the stored answer

#A decorator is a function that adds extra functionality to 
# another function without changing the original function's code.
#The @ symbol is called decorator syntax.
#wrapper is a inner function used to apply decorators
#not returning wrapper would give none