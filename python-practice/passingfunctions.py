# 13. apply_twice()
# This program applies a function two times to a number.

def add_three(n):              # Function to add 3
    return n + 3               # Return number after adding 3

def apply_twice(function, number):  # Accept a function and a number
    number = function(number)      # Apply function first time
    number = function(number)      # Apply function second time
    return number                 # Return final result

print(apply_twice(add_three, 5))   # Pass add_three function and number 5


# 14. process_text()
# This program converts text into uppercase and lowercase.

def uppercase(text):           # Function to convert into uppercase
    return text.upper()        # Return capital letters

def lowercase(text):           # Function to convert into lowercase
    return text.lower()        # Return small letters

def process_text(function, text):  # Accept a function and text
    return function(text)          # Call the passed function

print(process_text(uppercase, "Hello"))  # Convert Hello to uppercase
print(process_text(lowercase, "Hello"))  # Convert Hello to lowercase


# 15. apply_to_list()
# This program doubles every number in a list.

def double(n):                 # Function to multiply by 2
    return n * 2               # Return doubled number

def apply_to_list(function, numbers):  # Accept function and list
    result = []                       # Create an empty list

    for n in numbers:                 # Take each number from the list
        result.append(function(n))    # Double number and add to new list

    return result                     # Return the new list

print(apply_to_list(double, [1, 2, 3, 4]))  # Pass function and list


# 16. filter_numbers()
# This program separates even and odd numbers from a list.

def is_even(n):                # Function to check even number
    return n % 2 == 0          # Return True if remainder is 0

def is_odd(n):                 # Function to check odd number
    return n % 2 != 0          # Return True if remainder is not 0

def filter_numbers(condition, numbers):  # Accept condition and list
    result = []                          # Create an empty list

    for n in numbers:                    # Check each number
        if condition(n):                 # Check whether condition is True
            result.append(n)             # Add matching number to list

    return result                        # Return filtered list

numbers = [1, 2, 3, 4, 5, 6]             # Original list

print(filter_numbers(is_even, numbers))  # Get even numbers
print(filter_numbers(is_odd, numbers))   # Get odd numbers


# 17. calculate_discount()
# This program calculates the final price after a 10% discount.

def ten_percent(price):         # Function to calculate discount
    return price * 0.10         # Calculate 10% of the price

def calculate_discount(discount_function, price):  # Accept function and price
    discount = discount_function(price)            # Calculate discount amount
    return price - discount                        # Subtract discount from price

print(calculate_discount(ten_percent, 1000))  # Calculate final price


# 18. repeat_action()
# This program repeats a function a specified number of times.

def say_hello():                 # Function to print a message
    print("Hello Python")        # Print Hello Python

def repeat_action(function, times):  # Accept function and number of times
    for i in range(times):           # Repeat according to given number
        function()                   # Call the passed function

repeat_action(say_hello, 3)          # Print message 3 times


# 19. sort_data()
# This program sorts numbers in descending order using a function.

def negative(n):                # Function to return negative number
    return -n                   # Convert positive number into negative

def sort_data(numbers, key_function):  # Accept list and sorting function
    return sorted(numbers, key=key_function)  # Sort using passed function

numbers = [5, 2, 8, 1, 9, 3]    # Original list

print(sort_data(numbers, negative))  # Sort numbers in descending order