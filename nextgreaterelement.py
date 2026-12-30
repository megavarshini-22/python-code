a=list(map(int,input().split()))
for i in range(len(a)):
    next_greater=-1
    for j in range(i+1,len(a)):
        if a[j]>a[i]:
            next_greater=a[j]
            break
    print(next_greater,end=" ")