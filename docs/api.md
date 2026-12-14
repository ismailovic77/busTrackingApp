## POST /positions        (simulator → server)
Request:  { "bus_id": ..., "line": ..., "lat": ..., "lon": ..., "ts": ... }
Response: 201 code for ressource creation after usually a put or a post
desc: this is how the buses comunicate their live location , every 3 seconds a bus will send the information about its position , 
this will be saved in the dictionary for the latest position of the bus , then it will trigger the brodcaster process 
Errors:   400 request is not well handled , missing data in the request , or just unable to create the ressource in the dict 

## GET /lines             → list of lines (server to client) -> Static 

Request:  { "probably nothing needed here except for auth stuff if possible that's it "}
Response: 200 (ressources fetched correctly )
desc: Fetch the list of lines that we have to the client  
when they just open it , this request will fill the list of lines 
-- the question here is that this act actually triggers in the server the creation of the WS 
-- well that's impossible because the server cannot trigger the creation of a socket , so it will be two independent requests , the first 
Errors:   400 request is not well handled , networking issues , unable to send the data to the client , some database fetching issues , 


## GET /lines/{id}       client -> server : return (route GeoJSON)

Request:  {basic http header , id of the needed bus , etc }
Response: 200 resources fetched and sent correctly to the client 
desc: This will send the geoJson route to the client to draw it on the map for that specific bus line , at this point the ws is already established
so in the server side we will also call the subscribtion function to subscribe this ws to the dict of this bus line
Errors:   400 request is not well handled , networking issues , unable to conect , unable to accept the connection etc ...

## GET /lines/{id}/buses  → snapshot

Request:  {basic http header , id of the needed bus , etc }
Response: 200 resources fetched and sent correctly to the client 
desc: This will call the broadcast function on the server side on this line dict to send the snapshot of each bus where is it right now , 
weather it's active or not (probably better to send it from the server rather then giving the client code to do the work of figuring it out )
-- the question here is this actually needed or not , because i WAS THINKIING maybe we just call the broadcast function on a fixed time like every 3seconds on all bus lines like this is where every bus is (obviously to each subsciber they will get the line they subscribed for)
because for me a line dict is only created if there is at least one subscirber so we would always have a subscriber on the lines created , if there is no subscirpber we can delete that variable or the line dics will be empty anyway 
Errors:   400 request is not well handled , networking issues , unable to conect , unable to accept the connection etc ...




## WS /ws.   client -> server
Request:  { don't know exacrtly , but info from js to python code to upgrade the http connection to socket }
Response: 201 web socket created on memory and server is listening 
desc: This will create the webSocket , the chanel for communication between taht client and the server continously 
Errors:   400 request is not well handled , networking issues , unable to conect , unable to accept the connection etc ...