class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Name: {self.name}, Marks: {self.marks}")


students = []

while True:
    print("\n1.Add Student 2.Display Students 3.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        marks = int(input("Enter marks: "))
        s = Student(name, marks)
        students.append(s)

    elif choice == 2:
        for s in students:
            s.display()

    elif choice == 3:
        break