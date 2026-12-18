# Фамилия Имя, класс: Шамиев Амир 9м2



n = int(input())
a = list(map(int, input().split()))
k = 1
mx = 1
for i in range(1, n):
    if a[i] > a[i-1]:
        k += 1
    else:
        k = 1
    if k > mx:
        mx = k
print(mx)


