row=int(input("Enter number of rows:"))
col=int(input("Enter number of columns:"))
arr=[]
for i in range(row):
    a=[]
    for j in range(col):
        num=int(input("Enter the elements:"))
        a.append(num)
    arr.append(a)
print("2D array:")
for i in range(row):
    print(arr[i])
for i in range(row):
    total=0
    for j in range(col):
        total+=arr[i][j]
    print("Sum of row",i+1,":",total)
    