# Фамилия Имя, класс: akmaral
n = int(input())
a = list(map(int, input().split()))
counter = 1
best = counter
for i in range(n - 1):
    if a[i] < a[i + 1]:
        counter += 1
    else:
        counter = 1
    b = max(best, counter)
print(b)
