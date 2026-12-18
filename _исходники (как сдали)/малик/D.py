# Фамилия Имя, класс:
# Койлубаев Малик, 10
a,b = map(int,input().split())
count = 0
for i in range(a,b+1):
    if i != 1:
        prime = True
        for j in range(2,i):
            if i % j == 0:
                prime = False
        if prime == True:
            count+=1
print(count)
