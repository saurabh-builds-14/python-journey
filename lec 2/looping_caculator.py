def format_num(value):
    return int(value) if value.is_integer() else round(value, 4)


while True:
    choice = input("\n1: ADD | 2: SUB | 3: MUL | 4: DIV | 5: MOD | q: Quit -> ").strip().lower()
    if choice == "q":
        print("Goodbye!")
        break
    if choice not in {"1", "2", "3", "4","5"}:
        print("Invalid choice.")
        continue

    try:
        x = float(input("First number: "))
        y = float(input("Second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        continue

    match choice:
        case "1":
            ans = x + y
        case "2":
            ans = x - y
        case "3":
            ans = x * y
        case "4":
            if y == 0:
                print("Cannot divide by zero.")
                continue
            ans = x / y
        case "5":
            if y == 0:
                print("Cannot mod by zero")
                continue
            ans = x % y

    print(f"Answer: {format_num(ans)}")