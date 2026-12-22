a=list([1,0,4,6,0,2])
j=0
for i in range(len(a)):
    if a[i]!=0:
        a[j]=a[i]
        j+=1
while j<len(a):
    a[j]=0
    j+=1
print(a)            