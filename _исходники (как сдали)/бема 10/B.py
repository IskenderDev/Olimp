# Фамилия Имя, класс:
# Рахматова Бермет, 10

n = int(input())
a = list(map(int, input().split()))
count = 0
d = len(a)
while d>0:
    for j in a:
        if j < j+1:
            count += 1
    d -= 1
print(count)








