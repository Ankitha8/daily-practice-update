#File handling is used to create, read, write, and modify files using Python.It helps us store data permanently on a computer.
#open() is a built-in Python function used to open a file.
#"r" – Reads an existing file,"w" – Writes into a file and overwrites existing content.
#"a" – Adds new content at the end without deleting existing content.
#"w" creates a file if it doesn't exist and overwrites it if it already exists.
#"x" creates a new file but raises an error if the file already exists.
#when a missing file is opened in read mode Python raises a FileNotFoundError because the file does not exist
#read()	Reads the complete file,readline()	Reads one line,readlines()	Reads all lines and returns a list
#read(size) reads only a specific number of characters (or bytes) from a file
#write() writes a single string into a file,writelines() writes multiple strings from an iterable, such as a list.
#writelines() doesn't add newline characters automatically We must manually add \n if we want each string on a separate line
#We should close a file to release system resources and ensure buffered data is properly written.
#The with statement automatically closes the file after the block finishes, even if an exception occurs.
#A file pointer is the position inside a file where the next read or write operation will happen.
#tell() returns the current position of the file pointer.
#seek() moves the file pointer to a particular position.
#Relative path: Specifies a file location relative to the current working directory.
#Absolute path: Specifies the complete location of a file.
#Text mode ("t") reads and writes characters as strings.
#Binary mode ("b") reads and writes data as bytes.
#UTF-8 is a character encoding used to store and read text.It supports English and many other languages.
#FileNotFoundError It is an exception that occurs when Python tries to access a file that does not exist at the specified location
#Overwriting replaces the existing content with new content.
#Appending adds new content at the end without removing existing content.
#To read a file line by line We can use a for loop.
#file-related exceptions can be handled using try and except blocks.
#line-by-line reading useful for large files because it is memory-efficient
# because Python processes one line at a time instead of loading the entire file into memory.
#The truncate(size) method changes the size of a file to a specific number of bytes.
#Python's os module lets you manage the file itself on your computer perform file operations.
#flush() forces Python to save your written data to the file right now
#mode: r	Meaning:Read	file must exist:Yes
#w	        Write/overwrite	            No
#a	          Append	                No
#x	        Create new	              Must not exist
#r+	        Read and write	            Yes
#w+	        Read and write,overwrite	 No
#a+        	Read and append	             No
#rb	         Read binary	            Yes
#wb	         Write binary	              No
