# Фамилия Имя, класс:
# Койлубаев Малик, 10
a = input()
b = input()
count = 0
a1 = sorted(a)
b1 = sorted(b)
if a1 == b1:
    count = 0
else:
    count = max(len(a1),len(b1)) - min(len(a1),len(b1))
print(count)
