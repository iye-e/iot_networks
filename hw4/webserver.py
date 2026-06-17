from socket import *

s = socket()

s.bind(('', 8080))

s.listen(10)

print('웹 서버 실행 중...')

while True:

    c, addr = s.accept()

    data = c.recv(1024)

    msg = data.decode()

    req = msg.split('\r\n')

    try:

        filename = req[0].split()[1]

        if filename == '/':
            filename = '/index.html'

        filename = filename[1:]

        # 파일 종류별 처리

        if filename == 'index.html':

            f = open(filename, 'r', encoding='utf-8')

            mimeType = 'text/html; charset=utf-8'

            body = f.read()

            header = (
                'HTTP/1.1 200 OK\r\n'
                + 'Content-Type: ' + mimeType + '\r\n'
                + '\r\n'
            )

            c.send(header.encode())

            c.send(body.encode())

            f.close()

        elif filename == 'iot.png':

            f = open(filename, 'rb')

            mimeType = 'image/png'

            body = f.read()

            header = (
                'HTTP/1.1 200 OK\r\n'
                + 'Content-Type: ' + mimeType + '\r\n'
                + '\r\n'
            )

            c.send(header.encode())

            c.send(body)

            f.close()

        elif filename == 'favicon.ico':

            f = open(filename, 'rb')

            mimeType = 'image/x-icon'

            body = f.read()

            header = (
                'HTTP/1.1 200 OK\r\n'
                + 'Content-Type: ' + mimeType + '\r\n'
                + '\r\n'
            )

            c.send(header.encode())

            c.send(body)

            f.close()

        else:
            raise FileNotFoundError

    except:

        notFound = (
            'HTTP/1.1 404 Not Found\r\n'
            '\r\n'
            '<HTML><HEAD><TITLE>Not Found</TITLE></HEAD>'
            '<BODY>Not Found</BODY></HTML>'
        )

        c.send(notFound.encode())

    c.close()