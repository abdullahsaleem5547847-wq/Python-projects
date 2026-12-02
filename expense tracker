expenses = []

while True:
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("What was the expense? ")
        amount = float(input("How much did it cost? "))
        expenses.append({"name": name, "amount": amount})
        print("Expense added.")

    elif choice == "2":
        if not expenses:
            print("No expenses added yet.")
        else:
            for expense in expenses:
                print(f"{expense['name']}: ${expense['amount']:.2f}")

    elif choice == "3":
        total = sum(expense["amount"] for expense in expenses)
        print(f"Total expenses: ${total:.2f}")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Please choose an option from 1 to 4.")