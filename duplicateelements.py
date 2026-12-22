arr=list(map(int,input().split()))
senn=set()
for i in arr:
    if i in senn:
        print(i)
    else:
        senn.add(i)    