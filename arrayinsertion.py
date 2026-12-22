arr=list(map(int,input("Enter the array elements:").split()))
num=int(input("Enter the number to insert:"))
pos=int(input("Enter the position:"))
arr.append(0)
for i in range(len(arr)-1,pos,-1):
    arr[i]=arr[i-1]
arr[pos]=num
print(arr)