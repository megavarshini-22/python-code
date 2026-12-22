arr=list(map(int,input().split()))
long=[]
s=set(arr)
for i in s:
    if i-1 not in s:
        num=i
        temp=[i]
        while num+1 in s:
            num+=1
            temp.append(num)
            if len(temp)>len(long):
                long=temp
print(long)       