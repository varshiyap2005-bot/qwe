print("\t\t Functions-findingg maximum and minimum value")
def minmax(n):
    val=int(input("Enter a value:"))
    maximum=minimum=val
    for i in range(1,n):
        val=int(input("Enter a value:"))
        if maximum<val:
            maximum=val
        elif minimum>val:
            minimum=val
    return(maximum,minimum)
num=int(input("Enter n value:"))
minimum_maximum= minmax(num)
print("Maximum value:",minimum_maximum[0])
print("Minimum value:",minimum_maximum[1])
