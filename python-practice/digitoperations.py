# Store the given number in a variable
number = 123456

# Convert the number to a string so we can go through each digit one by one
num_str = str(number)

# Create variables to store our results
multiply_total = 1   # Start at 1 for multiplication (multiplying by 0 gives 0)
sum_total = 0        # Start at 0 for addition
even_count = 0       # Counter for even digits
odd_count = 0        # Counter for odd digits

# Set the first digit as both the largest and smallest to compare against later
largest = int(num_str[0])
smallest = int(num_str[0])

# Loop through each character (digit) in the string
for char in num_str:
    # Convert the single character back into an integer (whole number)
    digit = int(char)
    
    # Multiply the current digit with our running multiplication total
    multiply_total = multiply_total * digit
    
    # Add the current digit to our running sum total
    sum_total = sum_total + digit
    
    # Check if the digit is even (divisible by 2 with no remainder)
    if digit % 2 == 0:
        even_count = even_count + 1  # Add 1 to the even counter
    else:
        odd_count = odd_count + 1    # Otherwise, add 1 to the odd counter
        
    # Check if the current digit is bigger than our current largest
    if digit > largest:
        largest = digit  # Update largest to this new digit
        
    # Check if the current digit is smaller than our current smallest
    if digit < smallest:
        smallest = digit # Update smallest to this new digit

# Print all the final results clearly to the screen
print("Original Number:", number)
print("Multiplication of all digits:", multiply_total)
print("Sum of all digits:", sum_total)
print("Count of even digits:", even_count)
print("Count of odd digits:", odd_count)
print("Largest digit:", largest)
print("Smallest digit:", smallest)

n = int(input("Enter number of terms: "))

a = 0
b = 1

# Print Fibonacci series
for i in range(n):
    print(a, end=" ")

    # Calculate next number
    c = a + b

    # Update previous two numbers
    a = b
    b = c

n = int(input("Enter number of terms: "))

a = 0
b = 1

# Print Fibonacci series
for i in range(n):
    print(a, end=" ")

    # Calculate next number
    c = a + b

    # Update previous two numbers
    a = b
    b = c