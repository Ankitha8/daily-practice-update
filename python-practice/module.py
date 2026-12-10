#A module is a Python file containing reusable code.
#It can contain functions, variables, classes and statements.
#A module usually has a .py extension
#we use modules for Code reusability,Organize large programs,Avoid code repetition,Easy maintenance and testing.
#Importing modules
#Syntax	                                Purpose
#import math	                  Imports the module
#from math import sqrt	          Imports a specific function
#from math import sqrt, pi	      Imports multiple names
#import math as m	              Gives module an alias
#from math import *	              Imports public names
#A module is usually a single Python file, whereas a package is a directory that organizes multiple modules and possibly subpackages.
#The import statement makes another module available so we can use its functions, variables and classes.
#import math: Imports the module. Use math.sqrt().
#from math import sqrt: Imports only sqrt. Use sqrt() directly.
#An alias is an alternative name given to a module or imported name.
#from module import * It imports all public names from a module into the current namespace.
# It is discouraged because it can cause naming conflicts and makes code difficult to understand.
#five standard library modules 1.math,2.random,3.os,4.sys,5.datetime
#custom module is a module created by the programmer to store reusable code
#to create and import your own module Create a Python file and import it into another file.
#ModuleNotFoundError It is an error raised when Python cannot find the module being imported.
#module search path It is the list of locations Python searches to find an imported module. 
# We can inspect it using:import sys 
#                         print(sys.path)
#naming a file random.py causes problems Because Python might import our file instead of the actual standard library random module. This is called a module naming conflict.
#A module can contain functions, variables and classes along with executable statements.
#Top-level statements execute during the first import of that module in the current interpreter session.
# Python normally caches the imported module, so subsequent imports reuse it.
#modules help organize large applications by dividing a large application into smaller, manageable files. Each module can handle a specific responsibility, 
#making the application easier to maintain, test and reuse.
#Built-in modules:These modules come with Python.Eg: math, random, os, datetime, sys.
#User-defined modules:These are Python files created by programmers.Eg: calculator.py, student.py, employee.py
#Third-party modules:These are developed by external developers or communities.Eg: pandas, numpy, requests, matplotlib.
#Math module Used for mathematical operations.
#Random module Used to generate random numbers and select random items.
#Datetime module Used to work with dates and time.
#OS module Used to interact with the operating system, such as working with files and folders.
#Sys module Used to interact with Python's runtime environment.
#getcwd() gives the current working directory,listdir() displays the files and folders in a directory.
#Package:A collection of modules,Usually a directory,Organizes related modules,Eg: mypackage/
#__name__ is a special built-in variable in Python that stores the name of the current module.
#if __name__ == "__main__" It checks whether a Python file is being run directly or imported into another file.
#pip install is used to install external Python packages
#import: Imports the entire module.
#from import: Imports a specific function, class or variable from a module.
#__init__.py is a file used to identify and initialize a Python package. It can also contain package initialization code.
#sys.path is a list of directories where Python searches for modules when we import them.
#A circular import happens when two or more Python modules import each other.Example:file1.py imports file2.py. file2.py imports file1.py.
