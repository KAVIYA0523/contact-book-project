contacts = {}

while True:
    print("1 Add")
    print("2 View")
    print("3 Update")
    print("4 Delete")
    print("5 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name] = phone

    elif choice == "2":
        print(contacts)

    elif choice == "3":
        name = input("Name: ")
        if name in contacts:
            phone = input("New phone: ")
            contacts[name] = phone

    elif choice == "4":
        name = input("Name: ")
        if name in contacts:
            del contacts[name]

    elif choice == "5":
        break

