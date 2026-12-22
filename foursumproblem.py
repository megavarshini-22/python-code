num=list(map(int,input().split()))
target=int(input("Enter the target number:"))
result=[]
n=len(num)
for i in range(n):
    for j in range (i+1,n):
        for k in range(j+1,n):
            for l in range(k+1,n):
                if(num[i]+num[j]+num[k]+num[l]==target):
                    temp=sorted([num[i],num[j],num[k],num[l]])
                    if temp not in result:
                        result.append(temp)
print(result)