a=list(map(int,input().split()))
b=list(map(int,input().split()))
arr=sorted(a+b)
n=len(arr)
if n%2==0:
    median=(arr[n//2-1]+arr[n//2])/2
else:
    median=arr[n//2]
print(median)