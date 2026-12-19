class Student():
    def __init__(self, name, srn):
        self.name= name
        self.srn= srn
        
    def show_details(self):
        print(f"The name is {self.name}")
        print(f"The srn is {self.srn}")
        
    def criteria(self):
        marks= int(input("Enter your marks "))
        if marks>=90:
            print("Grade A")
        elif marks<90 and marks>70:
            print("Grade B")
        elif marks>60:
            print("Grade C")
        else:
            print("enter the valid marks")

    def eligibility(self):
        marks= int(input("Enter your marks "))
        if marks>90:
            print("eligible for scholorship")
        else:
            print("Retake for scholorship")
name= input("Enter the name ")
srn= int(input("Enter the srn "))
s1= Student(name, srn)
s1.show_details()
while True:
    print("_____website_____")
    print("1. Press for grade")
    print("2. press for eligibility")
    print("3. exit")

    choice= int(input("entr the choice"))
    if choice==1:
        s1.criteria()
    elif choice==2:
        s1.eligibility()
    elif choice==3:
        break
    else:
        print("enter correct number")