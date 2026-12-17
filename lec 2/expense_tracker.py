expenses = []

while True:
    action = input("\n[a]dd | [v]iew | [t]otal | [q]uit -> ").strip().lower()
    if action == "q":
        break
    elif action == "a":
        name = input("Expense name: ").strip()
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("Invalid amount.")
            continue
        expenses.append({"name": name, "amount": amount})
        print("Added.")
    elif action == "v":
        for i, item in enumerate(expenses, start=1):
            print(f"{i}. {item['name']} - {item['amount']}")
    elif action == "t":
        total = sum(item["amount"] for item in expenses)
        print(f"Total spent: {total}")
    else:
        print("Invalid option.")