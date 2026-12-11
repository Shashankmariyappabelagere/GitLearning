class Student():
    def __init__(self, name, marks):
        self.name=name
        self.marks= marks
    def show_details(self):
        print(f"the name of the student {self.name}")
        print(f"The marks is {self.marks}")
    def marks_status(self):
        if marks>=90:
            print("the grade A")
        elif marks<90 and marks>75:
            print("the grade B")
        else:
            print("the grade C")
name= input("enter the name ")
marks= int(input("enter the marks "))
s1= Student(name, marks)
s1.show_details()
s1.marks_status()