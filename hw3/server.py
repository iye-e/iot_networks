import socket
import re

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.bind(('localhost', 9000))

s.listen(1)

print("TCP 계산기 서버 실행 중...")

while True:

    client, addr = s.accept()

    print("접속 :", addr)

    while True:

        data = client.recv(1024)

        if not data:
            break

        expression = data.decode().strip()

        if expression == 'q':
            break

        expression = expression.replace(" ", "")

        try:

            result = ""

            if '+' in expression:

                a, b = expression.split('+')

                result = int(a) + int(b)

            elif '-' in expression:

                a, b = expression.split('-')

                result = int(a) - int(b)

            elif '*' in expression:

                a, b = expression.split('*')

                result = int(a) * int(b)

            elif '/' in expression:

                a, b = expression.split('/')

                result = round(int(a) / int(b), 1)

            else:

                result = "잘못된 식"

            client.send(str(result).encode())

        except Exception:

            client.send("오류".encode())

    client.close()  