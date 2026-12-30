def ll(x):
    c=0
    
    while x>0:
        c=c+1
        x=x//10
    return c

a=int(input())

sq=a*a 

if (a== (sq%(10**ll(a))) ):
    print("Automorphic")
else:
    print("Not Automorphic")