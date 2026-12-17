menu = {
    "1": ("Coffee", 40),
    "2": ("Sandwich", 80),
    "3": ("Juice", 50),
}
cart = []

while True:
    print("\n--- MENU ---")
    for key, (item, price) in menu.items():
        print(f"{key}. {item} - ₹{price}")
    print("c. Checkout & Exit")

    choice = input("Select item: ").strip().lower()
    if choice == "c":
        break
    if choice not in menu:
        print("Item not on menu.")
        continue

    item, price = menu[choice]
    cart.append((item, price))
    print(f"Added {item} (₹{price}).")

print("\n--- RECEIPT ---")
total = 0
for item, price in cart:
    print(f"- {item}: ₹{price}")
    total += price
print(f"Total: ₹{total}")