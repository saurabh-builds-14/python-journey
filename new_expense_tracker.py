def turn_into_num(user_text):
    if "." in user_text:
        return float(user_text)
    else:
        return int(user_text)


expenses = []
while True:
    action = input("\n[a]dd | [v]iew | [t]otal | [q]uit ->").strip().lower()
    if action == "q":
        break
    if action == "a":
        while True:
            name = input("Expense name: (or 'done' for Done): ").strip()
            if name.lower() == "done":
                break
            try:
                amount = turn_into_num(input("Amount: "))  # turns num into num and decimal into decimal
                if amount <= 0:  # if the user gives amount in neg
                    print("Invalid amount")
                    continue
            except ValueError:
                print("Invalid amount")
                continue
            expenses.append({"name": name, "amount": amount})
            print("Added")
    elif action == "v":
        for i, item in enumerate(expenses, start=1):
            print(f"{i}.{item['name']} - {item['amount']}")
    elif action == "t":
        total = sum(item["amount"] for item in expenses)
        print(f"Total spent: {total}")
    else:
        print("Invalid option!")


