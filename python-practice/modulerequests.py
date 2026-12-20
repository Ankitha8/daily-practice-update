#Driver	Simple explanation
#mysql-connector-python	: Official Oracle driver
#PyMySQL :	Pure Python driver
#mysqlclient :	C-based, generally faster
#SQLAlchemy	:Database toolkit and ORM
#pip install installs the package.
#import makes it available in your Python program
#DB-API 2.0 (PEP 249):- It is a standard followed by Python database drivers,
#It provides a common way to connect to databases and execute queries,
#It makes database code similar across different drivers.
#6 steps to connect Python to MySQL:
#connect() – Connect Python to MySQL.
#cursor() – Create a cursor to execute SQL.
#execute() – Run an SQL query.
#fetch() / commit() – Read results or save changes.
#cursor.close() – Close the cursor.
#conn.close() – Close the connection.
#connect() establishes a connection between Python and MySQL.
#We provide database details such as host, username, password and database name.
import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345",
    database="school"
)
#host:	Where MySQL is running, user:MySQL username
#password:	MySQL password, database:Database we want to use, conn:Connection object
#A cursor is an object used to execute SQL queries.It helps Python communicate with the database through the connection.
#cursor = conn.cursor() here think like:
#conn = Connection to the database,cursor = Tool used to execute SQL queries.
#execute() runs an SQL query.
#commit() permanently saves database changes,
#It is important after INSERT, UPDATE and DELETE when autocommit is disabled.
#if we don't use commit() The changes may not be saved when the connection closes.
#Remember: MySQL Connector has autocommit disabled by default.
#CRUD means four basic database operations.
#C – Create,	Add data,	INSERT, R – Read,	Retrieve data,	SELECT
#U – Update,	Modify data,	UPDATE, D – Delete,	Remove data,	DELETE
#%s is a placeholder,It represents a value that we pass separately to the SQL query,It makes queries safer.
#SQL injection is a security attack,An attacker tries to insert harmful SQL through user input,It can expose, modify or delete database information.