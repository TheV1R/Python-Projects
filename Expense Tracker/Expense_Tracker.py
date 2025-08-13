# Track expenses of the User 
expenses = []  # empty list to store all expenses

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        note = input("Enter note (optional): ")

        expense = [amount, category, note]  # store as list
        expenses.append(expense)

        with open("expenses.txt", "a") as file:
            file.write(f"{amount},{category},{note}\n")

        print("Expense added and saved!")
    elif choice == "2":
        print("\nYour Expenses:")

        try:
            with open("expenses.txt", "r") as file:
                for line in file:
                    # Remove newline, split by comma
                    amount, category, note = line.strip().split(",")
                    if note.strip():
                        print(f"{category} - ₹{amount} - {note}")
                    else:
                        print(f"{category} - ₹{amount}")
        except FileNotFoundError:
            print("No expenses recorded yet.")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")

