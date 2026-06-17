import socket
import struct

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.bind(('localhost', 9000))

s.listen(1)

print("서버 실행 중...")

while True:

    client, addr = s.accept()

    print("Connection from", addr)

    # 이름 받기
    name = client.recv(1024).decode()

    print("학생 이름 :", name)

    # 학번
    student_id = 20231287

    # 정수 -> 바이트 (네트워크 바이트 순서)
    data = struct.pack('!I', student_id)

    client.send(data)

    client.close()