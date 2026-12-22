a=list(map(int,input().split()))
b=[]
for i in a:
    if i not in b:
        count=a.count(i)
        print(i,"occurs",count,"times")
        b.append(i)