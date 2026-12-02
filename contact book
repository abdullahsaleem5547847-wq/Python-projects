contacts = {}

while True:
    print("\n1. Add a contact")
    print("2. Show all contacts")
    print("3. Search for a contact")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone number: ")
        contacts[name] = phone
        print("Contact saved.")

    elif choice == "2":
        if not contacts:
            print("No contacts saved yet.")
        else:
            for name, phone in contacts.items():
                print(f"{name}: {phone}")

    elif choice == "3":
        name = input("Enter the name to search for: ")
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else:
            print("Contact not found.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Choose an option from 1 to 4.")