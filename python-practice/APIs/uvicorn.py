#Uvicorn is a web server that runs Python web applications such as FastAPI and handles incoming HTTP requests.
#Uvicorn receives the request and passes it to the application so the correct function can handle it.
#Uvicorn is a web server.
#It runs ASGI applications such as FastAPI.
#It listens for incoming HTTP requests.
#It passes requests to the FastAPI application.
#It sends the application's response back to the client.
#It is commonly used during FastAPI development.

#When we create a FastAPI application, we need to start the server so that clients like browsers can send requests to it.
#Command to start the server:uvicorn main:app --reload
#uvicorn – starts the web server.main – the Python file name (main.py).
#app – the FastAPI application variable inside main.py.--reload – automatically restarts the server whenever we change the code.
#after running the command:
#Uvicorn starts the server,It listens for incoming requests,The FastAPI application becomes available.The client can send requests to it.
