# College Canteen Ordering System - Bill Calculation & Payment
# Created By: [Vasu Aggarwal]
# Course: Computer Science Fundamentals & Career Pathways

# Step 1: Define menu
menu = {
    "burger": 50,
    "pizza": 120,
    "pasta": 80,
    "coffee": 40,
    "sandwich": 60
}

print("---- College Canteen Menu ----")
for item, price in menu.items():
    print(f"{item.title()} : ₹{price}")

# Step 2: Take order from student
order = {}
n = int(input("\nEnter number of different items you want to order: "))

for i in range(n):
    item = input("Enter item name: ").lower()  
    if item in menu:
        qty = int(input(f"Enter quantity of {item.title()}: "))
        order[item] = order.get(item, 0) + qty
    else:
        print("❌ Item not available in menu. Please choose again.")

# Step 3: Calculate total bill
total_bill = 0
print("\n--- Order Summary ---")
for item, qty in order.items():
    cost = menu[item] * qty
    print(f"{item.title()} x {qty} = ₹{cost}")
    total_bill += cost

print("\nYour total bill is: ₹", total_bill)

# Step 4: Ask for payment method
if total_bill > 0:
    print("\nSelect Payment Method:")
    print("1. Cash")
    print("2. UPI")
    print("3. Card")
    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        method = "Cash"
    elif choice == "2":
        method = "UPI"
    elif choice == "3":
        method = "Card"
    else:
        method = "Invalid"

    # Step 5: Payment confirmation
    if method != "Invalid":
        print(f"\nProcessing {method} payment of ₹{total_bill} ...")
        print("✅ Payment Successful!")
        print("Order Confirmed! Please collect your receipt.")
    else:
        print("\n❌ Invalid payment option selected. Payment Failed!")
else:
    print("⚠️ No items ordered. Payment not required.")
