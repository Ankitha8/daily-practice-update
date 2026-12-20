#requests is a Python library used to send HTTP requests.
#It helps Python communicate with websites and APIs.
#We use it to get data from websites, send data and download files.
#It is not built into Python. We must install it using pip install requests
#API stands for Application Programming Interface.It allows two applications to communicate with each other.
#HTTP methods tell the server what operation we want to perform.
#GET:Get/read data,POST:Create new data,PUT:Replace existing data
#PATCH:Update part of data,DELETE:Delete data,HEAD:Get only response headers
#Query parameters are extra values sent in a URL,They help filter or search for specific data.
#A response object contains the information returned by the server,We usually store it in a variable such as r or response.
#Headers contain additional information about a request,They tell the server details such as authentication and the type of client.
#Authentication means verifying who the user is,It helps a server check whether a user has permission to access something.
#Cookies are small pieces of data stored by a website in a user's browser or managed by a client,
#They help websites remember login sessions and user information,Requests can send and receive cookies
#Timeout specifies how long Python should wait for a server,Without timeout, a request can wait indefinitely.Always use timeout in real applications.
#raise_for_status():It checks whether the HTTP response has an unsuccessful status code.
#requests.Session() is an object in Python's third-party requests library that lets you persist settings, cookies, and TCP connections across multiple HTTP requests.
#SSL helps secure communication between a client and a server,Requests verifies SSL certificates by default.
#HTTP status codes Status codes tell us what happened to our request.
#Upsert means INSERT + UPDATE,If a record does not exist, it inserts it,If the record already exists, it updates it.