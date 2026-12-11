# A small in-memory expense tracker
expenses = []

while True:
    print("\n1. Add expense  2. Show expenses  3. Total  4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        category = input("Category: ").strip()
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Amount must be positive.")
            else:
                expenses.append({"category": category, "amount": amount})
        except ValueError:
            print("Enter a valid amount.")
    elif choice == "2":
        for item in expenses:
            print(f"{item['category']}: {item['amount']:.2f}")
    elif choice == "3":
        print("Total:", sum(item["amount"] for item in expenses))
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
