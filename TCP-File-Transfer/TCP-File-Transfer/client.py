import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.connect(('localhost', 12345))

filename = input("Enter the filename: ")

s.send(filename.encode())

data = s.recv(4096).decode()

print("\nFile Contents:")
print(data)

s.close()
