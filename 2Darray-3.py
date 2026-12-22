n=int(input("Enter the size of a matrix:"))
arr=[]
for i in range(n):
    a=[]
    for j in range(n):
        num=int(input("Enter the elements:"))
        a.append(num)
    arr.append(a)
print("Diagonal elements:")
for i in range(n):
    for j in range(n):
        if arr[i]==arr[j]:
            print(arr[i][j],end=" ")
    