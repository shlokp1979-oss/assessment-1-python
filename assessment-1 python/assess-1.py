# FixTrack - Gadget Repair Tracking System
# Developed by: Trainee Python Developer at TechFix Solutions

import datetime

#  Global Variables
repair_orders = []     # List to store all repair orders
order_counter = 1      # Unique Order ID counter


#  Function 1: Add New Repair Order
def add_repair_order():
    global repair_orders, order_counter
    print("\n--- Add New Repair Order ---")
    customer_name = input("Customer Name: ")
    device_type = input("Device Type: ")
    issue = input("Device Issue: ")
    due_date = input("Due Date (YYYY-MM-DD): ")

    order = {
        "Order ID": order_counter,
        "Customer Name": customer_name,
        "Device Type": device_type,
        "Issue": issue,
        "Due Date": due_date,
        "Status": "Pending",
        "Repair Fee": 0,
        "Parts Cost": 0
    }

    repair_orders.append(order)
    print(f"\n Order added successfully! Order ID: {order_counter}")
    order_counter += 1


#  Function 2: View All Orders
def view_orders():
    print("\n--- All Repair Orders ---")
    if not repair_orders:
        print("No orders found.")
        return

    for order in repair_orders:
        print(
            f"\nOrder ID: {order['Order ID']}\n"
            f"Customer: {order['Customer Name']}\n"
            f"Device: {order['Device Type']}\n"
            f"Issue: {order['Issue']}\n"
            f"Due Date: {order['Due Date']}\n"
            f"Status: {order['Status']}"
        )


#  Function 3: Generate Bill
def generate_bill():
    global repair_orders
    print("\n--- Generate Bill ---")
    try:
        order_id = int(input("Enter Order ID: "))
    except ValueError:
        print(" Invalid input! Order ID must be a number.")
        return

    for order in repair_orders:
        if order["Order ID"] == order_id:
            if order["Status"].lower() == "completed":
                print(" Bill already generated for this order.")
                return

            try:
                parts_cost = float(input("Enter total parts cost (₹): "))
                repair_fee = float(input("Enter repair fee (₹): "))
                discount = float(input("Enter discount % (if any): ") or 0)
            except ValueError:
                print(" Invalid entry! Please enter numbers only.")
                return

            # Billing Calculations
            subtotal = parts_cost + repair_fee
            tax = subtotal * 0.18
            total_before_discount = subtotal + tax
            final_amount = total_before_discount - (total_before_discount * discount / 100)

            order["Parts Cost"] = parts_cost
            order["Repair Fee"] = repair_fee
            order["Status"] = "Completed"

            print("\n--- Invoice ---")
            print(f"Customer: {order['Customer Name']}")
            print(f"Device: {order['Device Type']}")
            print(f"Issue: {order['Issue']}")
            print(f"Parts Cost: ₹{parts_cost:.2f}")
            print(f"Repair Fee: ₹{repair_fee:.2f}")
            print(f"Tax (18% GST): ₹{tax:.2f}")
            print(f"Discount: {discount}%")
            print(f" Final Amount Payable: ₹{final_amount:.2f}")
            print("\n Billing complete! Thank you.")
            return

    print(" Order ID not found!")


#  Function 4: Main Menu
def main_menu():
    while True:
        print("\n===== FixTrack - Gadget Repair System =====")
        print("1. Add New Repair Order")
        print("2. View All Orders")
        print("3. Generate Bill")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_repair_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            generate_bill()
        elif choice == "4":
            print("\n Exiting FixTrack... Have a great day!")
            break
        else:
            print(" Invalid choice! Please try again.")


#  Run Program
if __name__ == "__main__":
    main_menu()
