#HTTP methods tell the server what action the client wants to perform.
#There are five important HTTP methods you must know.
#GET – Read Data,GET is used to retrieve or read data from the server.
#POST – Create Data,POST is used to create new data on the server.
#It usually contains a request body.Sending the same POST request multiple times may create duplicate records.
#PUT – Replace Entire Data PUT is used to replace an existing resource completely.
#PUT replaces the entire resource.Usually, we send all the required fields.It is used for complete updates.
#PATCH – Update Part of Data PATCH is used to update only a specific part of an existing resource.
#PATCH updates only selected fields.We send only the fields that need to change.It is used for partial updates.
#DELETE – Remove Data.DELETE is used to remove an existing resource from the server.
#DELETE removes existing data. It usually does not require a request body.

#A safe method is an HTTP method that only reads data and does not change anything on the server.
#An idempotent method means performing the same request multiple times produces the same final result on the server as performing it once.
#safe:doesn't change server data,Only reads data,Ex: GET
#Idempotent:Repeating the request gives the same final state,Can read or modify data,eg:POST,GET, PUT, DELETE
#PATCH is not guaranteed to be idempotent.
#All safe methods are idempotent, but all idempotent methods are not safe.

#An HTTP response is a message sent by the server back to the client after receiving and processing a request.
#Every HTTP request receives one response.
#An HTTP response has three main components: Status Code,Headers,Body
#A status code is a three-digit number that tells whether the request was successful or failed.
#Headers contain additional information about the response.
#Body contains the actual data returned by the server.
#A response can indicate success or failure.