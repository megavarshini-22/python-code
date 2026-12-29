arr=list(map(int,input().split()))
arr=list(set(arr))
arr.sort()
print(arr)
if len(arr)<2:
    print("Second largest element doesn't found")
else:
    print("second smallest element:",arr[1])
    print("second largest element:",arr[-2])