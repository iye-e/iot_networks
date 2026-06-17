import socket
import struct

sock = socket.socket(socket.AF_INET,
                     socket.SOCK_STREAM)

addr = ('localhost', 9000)

sock.connect(addr)

# 이름 전송
name = "이예원"

sock.send(name.encode())

# 학번 수신
data = sock.recv(4)

# 엔디언 변환
student_id = struct.unpack('!I', data)[0]

print("학번 :", student_id)

sock.close()