#Routing means deciding which function should handle a particular HTTP request.
#Routing connects an incoming request to the correct Python function.
#It matches the URL path and HTTP method.
#The function that handles the request is called a route handler.
#Different routes can perform different operations.
#Example: GET /students can be connected to get_students().
#eg:@app.get("/students")
#def get_students():
#    return ["Anu", "Ravi", "Priya"]
#@app.get("/students") – defines the route. GET – the HTTP method.
#/students – the URL path. get_students() – the Python function that handles the request.
#return – sends the result back.