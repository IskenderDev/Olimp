# Фамилия Имя, класс:
# Койлубаев Малик 10м
n = int(input())
money = [5000,2000,1000,500,200,100,50,20,10,5,3,1]
count = 0
for i in money:
    while n >= i:
        n-=i
        count+=1
print(count)



