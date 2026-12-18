# Фамилия Имя, класс: Балабаев Андрей 7м-1
a = int(input("запиши первую сторону треугольника "))
b= int(input("запиши  вторую сторону треугольника "))
c= int(input("запиши третью сторону треугольника "))
if 1< a <100:
    print("Yes")
else:
    print("No")
if 1 < b < 100:
    print("Yes")
else:
    print("No")
if 1< c <100:
    print("Yes")
else:
    print("No")
if a == b == c:
    print("EQUILATERAL")
if a == b or a == c or b == c:
    print("ISOSCELES")
if a != b and a != c and b != c:
    print("SCALENE")