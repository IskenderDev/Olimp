# Фамилия Имя, класс: Абдуразакова Аяна 9м2
n1 = int(input())
n2 = list(map(int, (input()).split()))
streak = 1
for i in range(n1):
    if n2[i] > n2[i-1]:
        streak += 1
    else:
        streak = 1
print(streak)