# Фамилия Имя, класс: арстанбекова акмарал 9м2

a, b = map(int, input().split())
counter = 0
for i in range(a, b):
    if i % 1 == 0 and i % i == 0:
        counter += 1
print(counter)
