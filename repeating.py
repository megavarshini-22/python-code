a=input()
b=[]
for i in a:
    if i in b:
        print(i)
        break
    else:
        b.append(i)