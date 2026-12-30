a=list(map(int,input().split()))
n=len(a)+1
for i in range(1,n):
    if not i in a:
        print("Missing number:",i)