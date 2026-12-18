# женишбеков арлен 8м:
m=0
n=1999
s=[5000,2000,1000,500,200,100,50,20,10,5,3,1]
if n>=s[0] or n%2==0:
    m += 1
    n-=s[0]
elif n>=s[1] or n%2==0:
    m+=1
    n-=s[1]
elif n>=s[2] or n%2==0:
    m += 1
    n-=s[2]
elif n>=s[3] or n%2==0:
    m += 1
    n-=s[3]
elif n>=s[4] or n%2==0:
    m += 1
    n-=s[4]
elif n>=s[5]or n%2==0:
    m += 1
    n-=s[5]
elif n>=s[6]or n%2==0:
    m += 1
    n-=s[6]
elif n>=s[7]or n%2==0:
    m += 1
    n-=s[7]
print(m)
print(n)
