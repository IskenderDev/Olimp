# Фамилия Имя, класс: Артур Абдуллаев 8M

def ars(a,b,c):
    if c+b>=60:
        return a+1, b+c-60
    else:
        return a, b+c

print(ars(15,45,15))