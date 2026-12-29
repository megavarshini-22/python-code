a = list(map(int, input("Enter elements: ").split()))
k = int(input("Enter rotation count: "))

n = len(a)
k = k % n

for i in range(k):
    last = a[-1]

    for j in range(n-1, 0, -1):
        a[j] = a[j-1]

    a[0] = last

print("Rotated array:", a)