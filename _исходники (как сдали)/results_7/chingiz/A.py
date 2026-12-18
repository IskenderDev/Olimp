#Чингиз Туратбеков 7м-1
triangle = int(input(a,b,c))
if a+b>c:
    print("NO")
if a==b or a==c:
    print("ISOSCELES")
if a==b and b==c:
    print("EQUILATERAL")
if a!=b and b!=c:
    print("SCALENE")
