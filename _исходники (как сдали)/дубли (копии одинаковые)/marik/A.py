# Фамилия Имя, класс:таиров марик 7м1

a = int(input())
s = int(input())
d = int(input())
sum = a+s+d
if a==0 or s==0 or d == 0:
    print("no")
elif 1<=a and 1<=s and 1<=d and a!=s and s!=d and a!=d:
    print(sum)
elif a == s and s == d:
    print("equilateral")
elif a==s or a==d or s==d:
    print("isosceles")
elif a!=s and a!=d and s!=d:
    print("scalene")

