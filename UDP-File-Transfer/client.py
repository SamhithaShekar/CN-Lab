
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ('localhost', 12346)

filename = input("Enter filename: ")

s.sendto(filename.encode(), server_address)

print("\nFile Contents:")

while True:
    data, addr = s.recvfrom(1024)

    if data == b'__END__':
        break

    print(data.decode(), end='')

print("\n")
s.close()
