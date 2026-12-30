a=int(input())
r=0
c=0

while a>0:
    if a%2==0:
    
        c=c+1
        a=a//2
    else:
        r = r + (10**c) 
        c=c+1
        a=a//2
    
print(r)
