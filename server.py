import socket
s=socket.socket()
s.bind(("localhost" , 9998))
s.listen(3)
while True:
    c , arr=s.accept()
    name=c.recv(1024).decode()
    print(arr , name)
    c.send(bytes("helo from guddu " , 'utf-8'))
    c.close()