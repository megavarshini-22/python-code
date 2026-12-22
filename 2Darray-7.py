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
print("Sorted matrix:")
for i in range(row):
    arr[i].sort()
    print(arr[i])