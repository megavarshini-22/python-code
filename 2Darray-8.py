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
print("Wave form:")
for i in range(col):
    if i % 2 == 0:
        for j in range(row):
            print(arr[i][j],end=" ")
    else:
        for j in range(row-1,-1,-1):
            print(arr[i][j],end=" ")