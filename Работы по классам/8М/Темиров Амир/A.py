# Темиров Амир, 8м:

h, m = map(int, input().split())
t = int(input())
m += t
if m > 59:
    m -= 60
    h += 1
if h > 23:
    h -= h
if h < 10 and m < 10:
    print(f"""
0{h}:0{m}
""")
elif h < 10:
    print(f"""
0{h}:{m}
""")
else:
    print(f"""
{h}:{m}
""")
