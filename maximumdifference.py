a=list(map(int,input().split()))
min_num=a[0]
max_diff=a[1]-a[0]
for i in range(1,len(a)):
    diff = a[i] - min_num

    if diff > max_diff:
        max_diff = diff

    if a[i] < min_num:
        min_num = a[i]

print("Maximum difference:", max_diff)