import socket

sock = socket.socket(socket.AF_INET,
                     socket.SOCK_STREAM)

sock.connect(('localhost',9000))

print("TCP 계산기")

while True:

    expression = input("계산식 입력(q 종료) : ")

    sock.send(expression.encode())

    if expression == 'q':
        break

    result = sock.recv(1024)

    print("결과 :", result.decode())

sock.close()