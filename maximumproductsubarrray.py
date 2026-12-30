a=list(map(int,input().split()))
max_product=a[0]
for i in range(len(a)):
    product=1
    for j in range(i,len(a)):
        product*=a[j]
        if product > max_product:
            max_product=product
print("Maximum product subarray:",max_product)