# Фамилия Имя, класс: Шамиев Амир 9м2


s = int(input())

nominali = [5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 3, 1]

count = 0

for x in nominali:
    count += s // x
    s %= x

print(count)

