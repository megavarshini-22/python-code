a = list(map(int, input().split()))
b = list(map(int, input().split()))

union = []

for i in a:
    if i not in union:
        union.append(i)

for i in b:
    if i not in union:
        union.append(i)

print("Union members:", union)