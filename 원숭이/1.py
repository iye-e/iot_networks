#슬라이싱 문제
str = 'Hello, IoT'

# A
print(str * 3) #3번 반복한 문자열을 출력 (띄어쓰기 없이 연속 3번) Hello, IoTHello, IoTHello, IoT

# B
print(str[:4]) #처음 4문자를 출력 Hell

# C
print(str[-5:]) #마지막 5문자를 출력 , IoT

# D
print(str.lower()) #소문자로 출력 hello, iot
print(str.upper()) #대문자로 출력 HELLO, IOT

# E
print(str[::-1]) #맨 뒤에서 부터 출력 ToI ,olleH
print(str[1:9:2]) #순서는 0, 1, 2, 3, ... el,I
# 1번째에서 9번째까지 2칸씩 띄어 출력, 띄어쓰기 포함