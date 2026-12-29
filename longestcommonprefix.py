n=int(input("Enter the number of string:"))
arr=[]
for i in range(n):
    s=input("Enter the string:")
    arr.append(s)
prefix=""
for i in range(len(arr[0])):
    ch=arr[0][i]
    for j in arr:
        if i>len(j) or j[i]!=ch:
            print("Longest common prefix:",prefix)
            exit()
    prefix+=ch
print("The longest common prefix:",prefix)