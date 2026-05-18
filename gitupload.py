i=int(input("Enter the first number:- "))
j=int(input("Enter the second number:- "))
k=int(input("Enter the third number:- "))

if(i>j and i>k):
    print(i,"is the greatest number")
elif(j>k):
    print(j,"is the greatest number")
else:
    print(k,"is the greatest number")