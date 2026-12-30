a=input("Enter a string:")
for i in a:
    if a.count(i)==1:
        print("First non repeating character:",i)
        break
    else:
        print("No first non repeating character")