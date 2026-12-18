# Акматов Нурбек, 7м-1:
a=int(input("1 сторона треугольника"))
b=int(input("2 сторона треугольника"))
c=int(input("3 сторона треугольника"))
if a!=b and a!=c or b!=c and b!=c or a!=c and b!=c or c != a and c!=b :
    print("SCALENE")
elif a==b==c:
    print("EQUILATERAL")
elif a==b and a!=c or a==c and a!=c or b==c and b!=a:
    print("ISOSCELES")
elif a+b < c or b+c < a or a+c < b :
    print("NO")
