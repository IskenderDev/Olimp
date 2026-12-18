# Фамилия Имя, класс: Таирова Эмилия 7м2(11)
g=int(input())
i=int(input())
f=int(input())
if g+i<=f or f+i<=g or f+g<=i:
    print("Невозможно")
elif g!=i and g==f or g!=f and g==i or g!=f and i!=g and f==i:
    print("Равнобедренный")
elif g==i==f:
    print("Равносторонний")
else:
    print("Все стороны разные")



