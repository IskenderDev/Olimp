# Фамилия Имя, класс:

n = int(input())
count = 0
nom = [2000, 1000, 500, 200, 100, 50, 20, 10, 5, 3, 1]

for i in nom:
    if n % i == 0:
        count += 1
        i += 1
    continue
print(count)
