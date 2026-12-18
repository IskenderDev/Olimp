# Сапаров Улукман 9м1

a, b = map(int, input().split())
counter = 0
delitel = 0
add = []
for i in range(a, b+1):
    for j in range(2, b+1):
        if i / j == 1.0:
            delitel += 0
        if delitel == 0:
            counter += 1
print(counter)