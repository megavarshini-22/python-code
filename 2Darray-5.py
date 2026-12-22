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
if row!=col:
    print("Not a Symmertic matrix")
else:
    flag=0
    for i in range(row):
        for j in range(col):
            if arr[i][j]!=arr[j][i]:
                flag=1
                break
if flag==0:
    print("Symmertic matrix")
else:
    print("Not a Symmertic matrix")