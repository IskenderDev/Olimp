# Фамилия Имя, класс:
s = int(input())
coins = [5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
counter = 0
for i in coins:
    counter += s // i
    s = s % i
print(counter)
