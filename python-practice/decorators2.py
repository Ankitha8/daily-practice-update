#A decorator is a function that adds extra functionality to another function without changing its original code
#We use decorators for:Logging,Authentication,Execution time calculation,Access control,Code reusability
#A wrapper function is an inner function inside a decorator that adds extra behaviour before or after calling the original function
#We use nested functions to create a wrapper that can access the original function and add extra functionality
#We return wrapper because we want the decorated function to execute the wrapper's behaviour whenever it is called.
#func refers to the function object.func() calls and executes the function.
#The @ symbol is shortcut syntax for applying a decorator
#we can pass arguments to a decorated function generally use *args and **kwargs inside the wrapper to accept different arguments
#We can apply multiple decorators to a single function.
#functools.wraps preserves the original function's metadata, such as its name and docstring, when using decorators
