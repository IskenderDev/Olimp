# Фамилия Имя, класс: Темирбаев Байсар 9м1
a = int(input())
b = int(input())
c = []
for i in range(a, b+1):
    if i  % 2 > 0 and i % 3 > 0 and i % 5 > 0 and i % 7 > 0 and i % 4 > 0 and i % 6 > 0 and i % 8 > 0 and i % 9 > 0 and i % a == 0 and i % 1 == 0:
        c.append(i)
    elif i % 2 == 0 and i % 5 > 0 and i % 7 > 0 and i % 4 > 0 and i % 6 > 0 and i % 8 > 0 and i % 9 > 0 and i % a == 0 and i % 1 == 0:
        c.append(i)
    elif i % 3 == 0 and i  % 2 > 0 and i % 5 > 0 and i % 7 > 0 and i % 4 > 0 and i % 6 > 0 and i % 8 > 0 and i % 9 > 0 and i % a == 0 and i % 1 == 0:
        c.append(i)
    elif i % 5 and i  % 2 > 0 and i % 7 > 0 and i % 4 > 0 and i % 6 > 0 and i % 8 > 0 and i % 9 > 0 and i % a == 0 and i % 1 == 0:
        c.append(i)
    elif i % 7 and i  % 2 > 0 and  i % 4 > 0 and i % 6 > 0 and i % 8 > 0 and i % 9 > 0 and i % a == 0 and i % 1 == 0:
        c.append(i)
    else :
        continue







print(len(c))




