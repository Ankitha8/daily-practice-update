#Built-in polymorphism means the same Python built-in function or operator can work differently with different data types.
#For example, len() works with strings, lists and tuples.
print(len("Python"))
print(len([10, 20, 30]))
print(len((10, 20, 30, 40)))
#len("Python") → Counts characters.
#len([10, 20, 30]) → Counts list elements.
#len((10, 20, 30, 40)) → Counts tuple elements.
#Same function, different data types and results.
print(10 + 20)
print("Hello " + "World")
print([1, 2] + [3, 4])
#Makes Python flexible.
#Reduces the need to write separate functions.
#Makes code easier to use.
#Supports different data types.
