class Calculator():
    def add(self):
        a=int(input("enter the value of a "))
        b=int(input("enter the value of b "))
        result= a+b
        print(f"result is {result}")
    def subtract(self):
        a=int(input("enter the value of a "))
        b=int(input("enter the value of b "))
        result= a-b
        print(f"result is {result}")
    def multiply(self):
        a=int(input("enter the value of a "))
        b=int(input("enter the value of b "))
        result= a*b
        print(f"result is {result}")
    def divide():
        a=int(input("enter the value of a "))
        b=int(input("enter the value of b "))
        result= a/b
c1=Calculator()

while True:
    print("----------------calculator-----------")
    print("1. press to add")
    print("2. press to subtract")
    print("3. press to multiply")
    print("4. press to divide")
    print("5. press to exit")
    choice= int(input("enter choice"))
    if choice==1:
        c1.add()
    elif choice==2:
        c1.subtract()
    elif choice==3:
        c1.multiply()
    elif choice==4:
        c1.divide()
    elif choice==5():
        break
    else:
        print("enter correct choice")
