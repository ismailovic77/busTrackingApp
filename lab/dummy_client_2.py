import socket
import time

SERVER_HOST="127.0.0.1"
SERVER_PORT=65432


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((SERVER_HOST, SERVER_PORT))

    while True:
        i = input("Enter the message you would like to send to the server from client 2 :")
        if i == "nothing":
            break
        s.sendall(i.encode())
        data = s.recv(1024)
        print(f"Received data : {data.decode()}")
    
print(f"Connection closed")
