import student
student.display_student("Rahul", 88)

import temp
temp_f = temp.celsius_to_fahrenheit(25)
print(f"25°C in Fahrenheit is: {temp_f}°F")
temp_c = temp.fahrenheit_to_celsius(98.6)
print(f"98.6°F in Celsius is: {temp_c}°C")

import stringoperations  as so
text = "Hello World"
print("Reversed:", so.reverse_string(text))
print("Vowels:", so.count_vowels(text))
print("Uppercase:", so.to_uppercase(text))

import employee
import student
salary = employee.annual_salary(50000)
print("Annual Salary:", salary)
student.display_student("Ananya", 92)

from mathtools import PI, add, multiply
# Use them directly without the module prefix
print("Value of PI:", PI)
print("Addition:", add(10, 5))
print("Multiplication:", multiply(10, 5))
