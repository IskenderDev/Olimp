# Сапаров Улукман 9м1

add = [5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 3, 1]
counter = 0
n = int(input())
for i in range(len(add)):
    while n >= add[i]:
        if n == 0:
            break
        elif n // add[i] > 0:
            n = n - add[i]
            counter += 1

print(counter)