# Фамилия Имя, класс:
# Рахматова Бермет, 10
a, b = map(int, input().split())
count = 0
for i in range(a, b+1):
    if i % i == 0 and i % 1 == 0:
        count += 1
print(count)

