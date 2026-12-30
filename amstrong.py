def ll(x):
    c=0
    
    while x>0:
        c=c+1
        x=x//10
    return c


a=int(input())

s=0
b=a
while b>0:
    s = s + ((b%10)**ll(a))
    b=b//10

if s==a:
    print("Amstrong")
else:
    print("Not Amstrong")