n=input("Enter a string:")
print("1.Find Length")
print("2.Uppercase to Lowercase")
print("3.Lowercase to Uppercase")
print("4.Reversed String")
print("5.find vowels")
op=int(input())
match op:
    case 1:
        print("The length is:",len(n))
    case 2:
        print("The uppercase of a letter is:",n.upper())
    case 3:
        print("The lowercase of a letter is:",n.lower())
    case 4:
        print("The reveresd string is:",n[::-1])
    case 5: 
        count=0
        for i in n.lower():    
            if i in "aeiou":
                count+=1
        print("The number of vowles are:",count) 
    case _:
        print("Give valid choice")                           