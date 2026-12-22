n = input("Enter the sentence: ")
res = ""

for i in n:
    if i.isupper():
        res += i.lower()
    elif i.islower():
        res += i.upper()
    else:
        res += i

print(res)