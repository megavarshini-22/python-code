n=int(input("Enter the number of elements:"))
arr=[]
for i in range(n):
    num=int(input("Enter the elements:"))
    arr.append(num)
even=[]
odd=[]
for i in arr:
    if i %2 ==0:
        even.append(i)
    else:
        odd.append(i)
print("Even numbers:",even)
print("Odd numbers:",odd)