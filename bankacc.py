class Bank():
    def __init__(self, name, age, accnum, balance):
        self.name=name
        self.age= age
        self.accnum= accnum
        self.balance=balance
    def show_details(self):
        print(f"The costumer name is {self.name}")
        print(f"The costumer age is {self.age}")
        print(f"The costumer accnum is {self.accnum}")
    def deposit(self):
        depo=int(input("enter the deposit to be added "))
        self.balance=depo+self.balance
        print(f"the update is {self.balance}")
    def withdraw(self):
        withd=int(input("enter the deposit to be added "))
        if withd<= balance:
            self.balance=withd+self.balance
            print(f"the update is {self.balance}")
        else:
            print("enter valid amt")

name= input("enter the name ")
age= int(input("enter the age "))
accnum= int(input("enter the acnum "))
balance= int(input("enter the balance "))
b1=Bank(name, age, accnum, balance)
b1.show_details()
while True:
    print("----------------bank-----------")
    print("1. press for deposit")
    print("2. enter for withdrawel")
    print("3. exit")

    choice= int(input("enter choice"))
    if choice==1:
        b1.deposit()
    elif choice==2:
        b1.withdraw
    elif choice==3:
        break
    else:
        print("enter correct choice")
