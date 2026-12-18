# Карабаев Алымбек, класс:7м2
a=int(input('1 сторона'))
b=int(input('2 сторона'))
c=int(input('3 сторона'))
if a+b==c or a+c==b or c+b==a:
    print('NO')
elif a==b and a==c and b==c:
    print('EQUILATERAL')
elif a==b or a==c or c==b:
    print('ISOSCELES')
elif a!=b and b!=c and c!=a:
    print('SCALENE')
