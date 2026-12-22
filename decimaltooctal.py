n=int(input("Enter the number:"))
octal=""
while n>0:
    rem=n%8
    octal=str(rem)+octal
    n=n//8
print(octal)