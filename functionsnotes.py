#A function is a block of reusable code that performs a specific task.
#We write a function once and call it whenever we need it.
#we use function to Making code easier to understand,easy debug and maintenance
#function name refers to the function,function call executes the function using parentheses ().
#def keyword to define a function.
#to call a function We use the function name followed by parentheses.
#Defining means creating a function using def,Calling means executing the function using its name and parentheses.
#We can define a function without calling it, but its body will not execute until it is called
#we can define one function inside another function It is called a nested function or inner function
#One function can call another function,A function can work without parameters,A function can accept multiple parameters.
#parameter is the variable Defined in function definition,argument is the actual values Passed during function call
#Positional arguments are values passed based on their position,Keyword arguments are passed using parameter names.
#we can mix positional arguments must come before keyword arguments.
#if we pass fewer or more arguments than required gives typeerror
#default argument is a backup value you give to a function when you create it,If we don't pass a value, Python uses the default value
#we can override a default argument by simply passing a new value when you call the function
#we can have multiple default arguments,a non-default parameter cannot come after a default parameter
#A function can return multiple values separated by commas, usually packed into a tuple.
#we should pass a function name without parentheses when another function expects a function object
# Because without parentheses, we pass the function itself; with parentheses, we execute it immediately
#The return statement sends a result from a function back to the place where the function was called.
#print() displays the output on the screen,return sends the result back to the caller so it can be reused
#if we don't write a return statement gives None
#we can write multiple return statements in one function but once a return statement executes, the function stops.
#A function can return any Python object, including lists, dictionaries, tuples and sets.
#after the return statement executes The function immediately terminates, and control goes back to the caller.
#any statement written after return will not execute because return immediately terminates the function.
#pass a function as an argument means passing one function to another function as an input.
#return inner returns the function itself, whereas return inner() executes the function and returns its result.
#passing a function as an argument is useful in Sorting and decorators
#*args allows a function to accept any number of positional arguments
#*args Accepts positional arguments,Stores values in a tuple,Uses one asterisk
#kwargs Accepts keyword arguments,Stores values in a dictionary,Uses two asterisks
#we can use *args and kwargs together
#args and kwargs are not fixed keywords We can use other names, but the asterisks are important.
#Argument unpacking means passing the elements of a list, tuple or dictionary as individual arguments using * or **
#variable scope means the area of a program where a variable can be accessed
#Variables created inside a function are called local variables. They are normally accessible only inside that function
#Variables created outside functions are called global variables. They can be accessed inside functions.
#The global keyword allows us to modify a global variable from inside a function.
#The nonlocal keyword allows an inner function to modify a variable belonging to its nearest enclosing function.
#LEGB defines the order in which Python searches for a variable.L – Local,E – Enclosing,G – Global,B – Built-in
#lambda function is a small anonymous function created using the lambda keyword,It can contain only one expression.
#lambda functions can have multiple arguments,we cannot use return in a lambda function bcaz Lambda functions automatically return the value of their expression
#lambda functions are commonly used with map(),filter(),sorted()
#nested function is a function defined inside another function,We use them to organize code, hide helper functions inside another function, and implement closures and decorators.
#recursive function is a function that calls itself
#base condition is the stopping condition that prevents a recursive function from calling itself forever.
#The function may continue calling itself until Python raises a RecursionError
#Recursion uses a function calling itself,Iteration uses loops like for and while
#we can assign a function to a variable
#higher-order function is a function that accepts another function as an argument or returns a function
#First-class functions means functions can be treated like regular objects
# Higher-order functions means a function accepts or returns another function.
#map() applies a function to every item in an iterable and returns a map iterator
#filter() selects items from an iterable based on a condition.
#map() transforms each element,filter() selects elements that satisfy a condition.

