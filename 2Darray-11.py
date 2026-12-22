arr=list(map(int,input("Enter the elements:").split()))
for i in range (len(arr)):
    flag=0
    for j in range (i+1,len(arr)):
        if arr[i]<=arr[j]:
            flag=1
            break
    if flag==0:
        print(arr[i],end=" ")
    