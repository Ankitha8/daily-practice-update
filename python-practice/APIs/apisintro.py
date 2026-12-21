#A client is a program or application that sends requests to a server to get data or perform an operation. 
# Examples include Chrome, mobile applications, React applications and Postman.
#A client is software, not a person.The client always starts the communication.
#The client sends requests to the server.The client receives responses from the server.
#A React application running in a browser is also a client.
#A client cannot directly access the server's database; it requests data through the server.

#A server is a program that waits for requests from clients, processes those requests and sends responses back.
#A server waits for incoming requests.It receives and processes client requests.It sends responses back to clients and waits for the next request.
#A port is a numbered communication point used by programs.
#Server hardware is the physical or cloud computer.
#Server software is the program that handles requests, such as Uvicorn.
#Localhost (127.0.0.1) refers to the same computer.
#Example: When you run FastAPI on your laptop:
#http://127.0.0.1:8000
#Your laptop acts as server hardware.Uvicorn acts as server software.Chrome acts as the client.
#All three can work on the same computer!

#HTTP stands for HyperText Transfer Protocol.
#It is a set of rules that allows a client and a server to communicate with each other over the web.
#Ex: When you open a website in Chrome, Chrome uses HTTP or HTTPS to communicate with the server.
#An HTTP request is a message sent by a client to a server asking for information or requesting an action.
#An HTTP request has four main components:Method,URL,Headers,Body
#A method tells the server what action the client wants to perform.
#GET:Retrieve data.POST:Create new data.PUT:Replace existing data.PATCH:Update part of the data.DELETE:Remove data.
#URL stands for Uniform Resource Locator.It is the address of the resource that the client wants to access.
#Parts of a URL http://127.0.0.1:8000/students/101?fields=name
#http:Scheme,127.0.0.1:Host,8000:Port,/students/101:Path,?fields=name:Query string
#Scheme: Defines which communication protocol is used. HTTPS is the secure, encrypted version of HTTP.
#Host: Identifies which computer to contact.
#Port: Identifies the communication point on that computer.
#Path: Identifies the particular resource.
#Query string: Provides additional information or filters.
#Headers contain additional information about the request.They are written as name-value pairs.
#The body contains the actual data being sent to the server.
#GET and DELETE requests normally have no body. POST, PUT and PATCH usually have a body.
