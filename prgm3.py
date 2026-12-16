print("\t\t LOOPS-finding factorial of a number")
n=int(input("Enter the value:"))
if n<0:
    print("No factorial for negative numbers")
elif n==0:
    print("The factorial of 0 is 1")
else:
    f=1
    for i in range(1,n+1):
        f=f*i
    print("The factorial of",n,"is",f)
    
