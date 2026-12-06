import socket

target="127.0.0.1"

for port in range(1,1025):

    sock=socket.socket()

    result=sock.connect_ex((target,port))

    if result==0:
        print(f"Port {port} Open")

    sock.close()
