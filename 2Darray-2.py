row=int(input("Enter number of rows:"))
col=int(input("Enter number of columns:"))
arr=[]
for i in range(row):
    a=[]
    for j in range(col):
        num=int(input("Enter the number:"))
        a.append(num)
    arr.append(a)
new=[]
for i in range(row):
    for j in range(col):
        new.append(arr[i][j])
new.sort()
if len(set(new))<2:
    print("Sscond largest element is not exist")
else:
    new=list(set(new))
    new.sort()    
    print("Ther second largest element is",new[-2])