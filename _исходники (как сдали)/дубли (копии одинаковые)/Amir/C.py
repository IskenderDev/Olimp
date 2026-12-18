# Фамилия Имя, класс:Амир Шамиев 9м2


a = input()
b = input()
s = 0
for x in 'abcdefghijklmnopqrstuvwxyz':
    s += abs(a.count(x) - b.count(x))
print(s)
