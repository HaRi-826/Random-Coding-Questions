a=int(input())


def summer(a):
    s=0   
    while (a>0):
        s = s + (a%10)
        a = a//10
    return s

x=summer(a)

while x>=10:
    x=summer(x)

print(x)
