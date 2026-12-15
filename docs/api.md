## POST /positions (simulator → server)

#### Request
`{ "bus_id": ..., "line": ..., "lat": ..., "lon": ..., "ts": ... }`

#### Response
**201 Created**: resource created, usual after a POST.
(Some APIs use 200 or 204 here, since we overwrite the latest position rather than create a new resource.)

#### Description
This is how the buses communicate their live location: every 3 seconds a bus sends its position.
It is saved in the dictionary of latest positions per bus, then it triggers the broadcaster.

#### Errors
- **400 Bad Request**: body is not valid JSON
- **422 Unprocessable Entity**: JSON is valid but a field is missing or wrong (lat not a number…)
- **404 Not Found**: the line doesn't exist
- **500 Internal Server Error**: the server failed while saving (our bug, not the client's)

## GET /lines (client → server), static

#### Request
No body. A GET only has headers (auth later, e.g. `Authorization: Bearer …`).

#### Response
**200 OK** + list of lines

#### Description
Fetches the list of lines when the user opens the app, to fill the list.

> **Question:** does this request create the WS on the server?
> **No.** The server cannot open a socket to the client. Only the client can open one, so they are two independent requests.

#### Errors
- **500 Internal Server Error**: failed to read the lines (DB / file error)
- **503 Service Unavailable**: server overloaded or a dependency is down

## GET /lines/{id} (client → server): route GeoJSON

#### Request
Line id in the path (e.g. `/lines/12`), no body.

#### Response
**200 OK** + GeoJSON of the route

#### Description
Sends the GeoJSON route so the client can draw that line on the map.

> **Issue & solution:** I wanted to subscribe the client inside this GET. That's impossible: it is a separate HTTP request, and the server has no way to know which socket belongs to this client.
> So after this GET, the client sends a `subscribe` message on the already open socket.

#### Errors
- **404 Not Found**: line {id} doesn't exist
- **500 Internal Server Error**

## GET /lines/{id}/buses (client → server): snapshot

#### Request
Line id in the path, no body.

#### Response
**200 OK** + current positions of the line's buses (`[]` if none, still 200)

#### Description
Sends the current positions so the buses show on the map immediately.

> I thought about skipping it and waiting for the broadcast, but the user would stare at an empty map for up to 3 s, and broadcasts only reach subscribed sockets.
> So: snapshot via HTTP, then live updates via WS.

#### Errors
- **404 Not Found**: line {id} doesn't exist
- **500 Internal Server Error**

## WebSocket: /ws

#### Request
A normal HTTP GET with the headers `Upgrade: websocket`, `Connection: Upgrade` and `Sec-WebSocket-Key`.
The browser adds them for you when JS calls `new WebSocket("ws://…/ws")`.

#### Response
**101 Switching Protocols**. No resource is created: the same TCP connection changes protocol.

#### Description
Creates the channel for continuous two-way communication between that client and the server.

#### Errors (handshake only, before the 101)
- **400 Bad Request**: missing or invalid upgrade headers
- **403 Forbidden**: not allowed (later: bad origin / auth)

#### On disconnect
- The socket closes with a close code: `1000` normal, `1001` going away (tab closed), `1006` dropped without a close frame
- The server must remove that socket from every subscriber set, or the broadcaster will keep writing to a dead socket
- Subscriptions live on the connection, so they are lost. The client reconnects, sends `subscribe` again, and calls the snapshot to refill the map

#### Client → Server
- `subscribe` `{ type, line_id }`
- `unsubscribe` `{ type, line_id }`

#### Server → Client
- `position_update` `{ type, line_id, bus_id, lat, lon, ts }`
- `error` `{ type, code, message }`: e.g. unknown type, unknown line_id