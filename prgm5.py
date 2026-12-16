print("\t\t EXCEPTION HANDLING")
try:
    num1=int(input("Enter the numerator:"))
    num2=int(input("Enter the denominator:"))
    result=num1/num2
    print("Result:",result)
except ZeroDivisionError:
    print("Error:Divisible by zero is not possible")
except ValueError:
    print("Error: Enter a valid number")
except Exception as e:
    print("Error Occured",str(e))
finally:
    print("Executed ")
    
