# Фамилия Имя, класс:
# Койлубаев Малик 10м
n = int(input())
temp = list(map(int,input().split()))
count = 1
mx = 1
for i in range(0,n-1):
    if temp[i] < temp[i+1]:
        count += 1
    else:
        mx = max(count,mx)
        count = 1
mx = max(mx,count)
print(mx)