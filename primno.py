a = int(input())

if a < 2:
    print("not prime")
else:
    for i in range(2, a//2+1):
        if a % i == 0:
            print("not prime")
            break
    else:
        print("prime")