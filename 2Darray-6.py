row=int(input("Enter number of row:"))
col=int(input("Enter number of column:"))
arr=[]
for i in range(row):
    a=[]
    for j in range(col):
        num=int(input("Enter the element:"))
        a.append(num)
    arr.append(a)
for i in range(row):
    print(arr[i])
flag=0
for i in range(row):
    min_value=min(arr[i])
    col_index=arr[i].index(min_value)
    largest=True
    for j in range(row):
        if arr[j][col_index]>min_value:
            largest=False
            break
    if largest:
        print("Saddle point:",min_value)
        flag=1
if flag==0:
    print("No Saddle point exits")