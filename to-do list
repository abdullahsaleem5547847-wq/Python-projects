tasks = []

while True:
    print("\n1. Task add karo")
    print("2. Tasks dekho")
    print("3. Task complete karo")
    print("4. Band karo")

    choice = input("Option chuno: ")

    if choice == "1":
        task = input("Naya task: ")
        tasks.append({"name": task, "done": False})
        print("Task add ho gaya.")

    elif choice == "2":
        if not tasks:
            print("Abhi koi task nahi.")
        for number, task in enumerate(tasks, start=1):
            status = "✓" if task["done"] else " "
            print(f"{number}. [{status}] {task['name']}")

    elif choice == "3":
        number = int(input("Kaunsa task complete hua? Number likho: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["done"] = True
            print("Task complete mark ho gaya.")
        else:
            print("Yeh task number maujood nahi.")

    elif choice == "4":
        break

    else:
        print("Option 1 se 4 ke darmiyan chuno.")