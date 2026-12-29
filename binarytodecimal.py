n=int(input("Enter the number:"))
decimal=0
power=0
while n>0:
    rem=n%10
    decimal+=rem *(2**power)
    n=n//10
    power+=1
print(decimal)

    