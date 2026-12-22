arr=list(map(int,input().split()))
for i in range (len(arr)):
    left=sum(arr[:i])
    right=sum(arr[i+1:])
    if left==right:
        print(i)
        break
else:
    print(-1)    