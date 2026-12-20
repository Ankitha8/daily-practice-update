#These methods retrieve data from the database:
#fetchone()	Retrieves one row,fetchall()Retrieves all remaining rows,fetchmany(n)Retrieves the next n rows
#Use fetchmany() when working with large amounts of data to avoid loading everything into memory.
#Normally, MySQL returns rows as tuples,With a dictionary cursor, rows are returned as dictionaries.
#commit() saves changes,rollback() cancels uncommitted changes.
#Autocommit automatically saves every database operation.In MySQL Connector, it is OFF by default.
#We can enable it using: conn.autocommit = True If enabled, every statement commits immediately.
#Error handling prevents a program from crashing unexpectedly.We use try and except to handle database errors.
#Common errors:-
#IntegrityError: Duplicate key or constraint violation
#ProgrammingError: SQL syntax error or missing table
#OperationalError: Connection or server problem
#InterfaceError: Problem with database connection interface
#we should close connections because:
#Connections consume database resources,If we don't close them, too many connections may remain open.
#We use cursor.close() and conn.close()
#The finally block is useful because it runs whether an error happens or not.
#Connection pooling means keeping multiple database connections ready for reuse,
#Instead of opening a new connection every time, we reuse an available connection.It saves time and improves performance.
#Hardcoding means writing passwords directly inside Python code,
#It is unsafe because other people may see the password,We can store credentials in environment variables.
#import os
#password = os.getenv("DB_PASSWORD") This retrieves the password from an environment variable.