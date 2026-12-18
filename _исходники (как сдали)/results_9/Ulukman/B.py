#Сапаров Улукман 9м1

n = int(input())
add = []
counter = 1
for i in range(1, n+1):
    temp = int(input())
    add.append(temp)

for x in range(len(add)-1):
    if len(add) == 1:
        break
    elif add[x] < add[x+1]:
        counter += 1
print(counter)