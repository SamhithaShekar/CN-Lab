
import socket
import os

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

s.bind(('localhost', 12346))

print("UDP Server is waiting for client...")

filename, addr = s.recvfrom(1024)
filename = filename.decode()

print("Requested file:", filename)

if os.path.isfile(filename):
    with open(filename, 'rb') as f:
        while True:
            data = f.read(1024)

            if not data:
                break

            s.sendto(data, addr)

    s.sendto(b'__END__', addr)

else:
    s.sendto(b'File not found!', addr)
    s.sendto(b'__END__', addr)

print("File transfer completed.")

s.close()
