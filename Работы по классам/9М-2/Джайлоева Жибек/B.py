# Джайлоева Жибек, 9м2:

n = int(input())
numbers = input().split()
prev = -100
cur_len = 0
max_len = 0
for x in numbers:
    temp = int(x)
    if temp > prev:
        cur_len += 1
    else:
        cur_len = 1
    if cur_len > max_len:
        max_len = cur_len
    prev = temp
print(max_len)