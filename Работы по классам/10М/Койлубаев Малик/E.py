# Фамилия Имя, класс:
# Койлубаев Малик,10
string = input()
n = [string[i] for i in range(0,len(string))]
count = 0
if (n[1] == '(' and n[-1] == ')') or (n[1] == '[' and n[-1] == ']') or (n[1] == '{' and n[-1] == "}"):
    count+=2
for i in range(0,len(n)):
    if (n[i] == '(' and n[i+1] == ')') or (n[i] == '[' and n[i+1] == ']') or (n[i] == '{' and n[i+1] == "}"):
        count += 2
print(count)
