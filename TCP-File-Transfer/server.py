
import socket
import os

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.bind(('localhost', 12345))
s.listen(1)

print("Server is waiting for connection...")

conn, addr = s.accept()
print("Connected to client:", addr)

filename = conn.recv(1024).decode()

if os.path.isfile(filename):
    with open(filename, 'r') as f:
        data = f.read()

    conn.send(data.encode())
else:
    conn.send("File not found!".encode())

conn.close()
s.close()
