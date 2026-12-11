class Bank():
    def __init__(self, name, accnum, balance):
        self.name= name
        self.accnum= accnum
        self.balance= balance
    def show_details(self):
        print(f"The name of customer is {self.name}")
        print(f"The account number {self.accnum}")
        print(f"The balance is {self.balance}")
    def deposit(self):
        money=int(input("enter the amount to be deposit "))
        self.balance= money+self.balance
        print(f"The balance is {self.balance}")
    def withdraw(self):
        money= int(input("enter amount to withdraw "))
        if self.balance>=money:
            self.balance=self.balance-money
            print(f"The balance is {self.balance}")
        else:
            print("enter correct amt")
    def loan(self):
        if self.balance> 1000:
            print("You can apply for loan")
        else:
            print("the balance is not enough for loan")
name=input("Enter the name ")
accnum = int(input("Enter account number "))
balance= int(input("Enter balance "))
b1=Bank(name, accnum, balance)
b1.show_details()
while True:
    print("_________bank__________")
    print("1. To deposit")
    print("2. To withdraw")
    print("3. To loan")
    print("4. Exit")

    choice= int(input("enter the choice"))
    if choice==1:
        b1.deposit()
    elif choice==2:
        b1.withdraw()
    elif choice==3:
        b1.loan()
    elif choice==4:
        break
    else:
        print("enter correct")