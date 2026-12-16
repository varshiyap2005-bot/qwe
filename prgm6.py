print("\t\t INHERITANCE \n")
class Addition:
    def add(self):
        a=int(input("Enter a value:"))
        b=int(input("Enter b value:"))
        c=a+b
        print("Addition:",c)
class Subtraction:
    def sub(self):
        x=int(input("Enter x value:"))
        y=int(input("Enter y value:"))
        z=x-y
        print("Subtraction:",z)
class Input(Addition, Subtraction):
    def base(self):
        self.add()
        self.sub()
obj=Input()
obj.base()

