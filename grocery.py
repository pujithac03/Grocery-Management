import datetime

# Item database (could be extended or replaced with a file/database)
items = {
    "rice": 50,
    "sugar": 40,
    "milk": 25,
    "bread": 30,
    "oil": 100
}

cart = {}
total = 0

print("----- Welcome to Python Grocery Store -----\n")
print("Available Items:")
for item, price in items.items():
    print(f"{item.capitalize()} - ₹{price}/unit")

while True:
    choice = input("\nEnter item name to add to cart (or 'done' to finish): ").lower()
    if choice == 'done':
        break
    elif choice in items:
        qty = int(input(f"Enter quantity of {choice}: "))
        cart[choice] = cart.get(choice, 0) + qty
        print(f"Added {qty} x {choice}")
    else:
        print("Item not found!")

# Generate bill
print("\n\n========= BILL =========")
print(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("------------------------")
print(f"{'Item':<10}{'Qty':<5}{'Price':<10}{'Total'}")
print("------------------------")

for item, qty in cart.items():
    price = items[item]
    subtotal = price * qty
    total += subtotal
    print(f"{item:<10}{qty:<5}{price:<10}{subtotal}")

tax = total * 0.05
grand_total = total + tax

print("------------------------")
print(f"{'Subtotal':<25}₹{total:.2f}")
print(f"{'Tax (5%)':<25}₹{tax:.2f}")
print(f"{'Grand Total':<25}₹{grand_total:.2f}")
print("========================")
print("Thank you for shopping with us!")

