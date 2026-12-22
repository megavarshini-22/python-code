row=int(input("Enter number of row:"))
col=int(input("Enter number of column:"))
arr=[]
for i in range(row):
    a=[]
    for j in range(col):
        num=int(input("Enter the elements:"))
        a.append(num)
    arr.append(a)
print("Original matrix:")
for i in range(row):
    print(arr[i])
print("Boundary element:")
for i in range(row):
    for j in range(col):
        if i==0 or i==row-1 or j==0 or j==col-1:
            print(arr[i][j],end=" ")