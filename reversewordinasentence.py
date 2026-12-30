a=input("Enter a sentence:")
words=a.split()
result=[]
for word in words:
    result.append(word[::-1])
print(" ".join(result))