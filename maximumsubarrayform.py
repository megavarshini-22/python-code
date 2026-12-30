a=list(map(int,input().split()))
max_sum=a[0]
current_sum=a[0]
for i in range(1,len(a)):
    current_sum=max(a[i],current_sum+a[i])
    if current_sum>max_sum:
        max_sum=current_sum
print("Maximum subarray form:",max_sum)