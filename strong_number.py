a=int(input())
s=0
b=0

def fact(x):
    r = 1
    while x>0:
        r = r * x
        x = x - 1
        
    return r


b=a
while (b>0):
    s = s + fact(b%10) 
    b = b // 10

if (s == a):
    print("strong number")
else:
    print("not strong number")


