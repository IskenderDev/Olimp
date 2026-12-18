# Джайлоева Жибек, 9м2:
a = int(input())
b = int(input())
count = 0
for x in range (a, b+1):
    if x < 2:
        continue
    is_prime = True
    for d in range(2, int(x**0,5)+1):
        if x%d ==0:
            is_prime = False
            break
    if is_prime:
        count = count +1
print(count)