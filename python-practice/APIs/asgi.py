#ASGI stands for Asynchronous Server Gateway Interface.
#ASGI is a standard that defines how a Python web server communicates with a Python web application.
#Uvicorn is an ASGI server, and FastAPI is an ASGI-compatible framework.
#A web server like Uvicorn needs a standard way to communicate with a framework like FastAPI.
# ASGI provides that communication standard.
#Uvicorn – runs the web server.
#ASGI – provides the communication standard.
#FastAPI – handles the application logic and routes.
#Think of ASGI as a common language that helps Uvicorn and FastAPI communicate.

#web application work:
#A client sends an HTTP request to the server.
#  Uvicorn receives it and communicates with FastAPI through ASGI. 
# FastAPI routing finds the correct Python function, which processes the request and returns a response, usually in JSON format.
#In simple,client-uvicorn-ASGI-FastAPI Routing-python function-HTTP Response
