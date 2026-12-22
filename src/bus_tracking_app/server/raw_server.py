import socket

HOST = "127.0.0.1"
PORT = 65432 

#create the socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    #bind the socket 
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    # listen to incoming connections
    s.listen(5)

    #mainloop
    while True:
        #accepts a new connection form a client 
        conn, addr = s.accept()
        print(f"connected by {addr}")

        with conn:
            while True:
                data = conn.recv(1024)
                print(data)
                if not data:
                    break
                conn.sendall(b"Hy from the server, the message is received")
        #conn.close() no need for it because with block closes it itself