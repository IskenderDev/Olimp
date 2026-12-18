#Нуржанов Жанай 7м-2
a = int(input("1 cторона"))
b = int(input("2 сторона"))
c = int(input("3 сторона"))
if a+b==c or b+c==a or a+c==b:
 print("NO")
elif a==b and b==c and c==a:
 print("EQUILATERAL")
elif a==b or a==c or b==c or b==a or b==c :
 print("ISOSCELES")
elif a!=b or a!=c or b!=c or b!=a or b!=c :
 print("SCALENE")
