class ContactBook:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, number):
        self.contacts[name] = number

    def search_contact(self, name):
        if name in self.contacts:
            print("Number:", self.contacts[name])
        else:
            print("Contact not found")

    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print("Deleted")
        else:
            print("Contact not found")


cb = ContactBook()

while True:
    print("\n1.Add 2.Search 3.Delete 4.Display 5.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        name = input("Name: ")
        num = input("Number: ")
        cb.add_contact(name, num)

    elif ch == 2:
        name = input("Enter name: ")
        cb.search_contact(name)

    elif ch == 3:
        name = input("Enter name: ")
        cb.delete_contact(name)

    elif ch == 4:
        print(cb.contacts)

    elif ch == 5:
        break