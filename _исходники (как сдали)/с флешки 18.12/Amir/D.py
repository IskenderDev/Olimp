# Фамилия Имя, класс: Шамиев Амир 9м2


a, b = map(int, input().split())

is_popa = [True] * (b + 1)
is_popa[0] = False
is_popa[1] = False
for i in range(2, int(b ** 0.5) + 1):
    if is_popa[i]:
        for j in range(i * i, b + 1, i):
            is_popa[j] = False
count = 0
for i in range(a, b + 1):
    if is_popa[i]:
        count += 1

print(count)