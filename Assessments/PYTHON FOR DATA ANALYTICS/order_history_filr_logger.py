import json

def view_orders(orders):
    print("View the orders:")
    for order in orders:
        print(f"Customer: {order['customer_name']}  Items: {order['items']}  Total: {order['total_amount']}  Status: {order['order_status']}")

def main():
    try:
        cust_name = input("Enter your name: ")
        items = [item.strip() for item in input("Enter the items you want to order (comma-separated): ").split(",") if item.strip()]
        total_amount = float(input("Enter the total amount of your order: "))
        order_status = input("Enter the order status (e.g., 'delivered', 'pending'): ")
    except ValueError:
        print("Invalid input. Please enter the correct information.")
        exit()
    
    try:
        with open("C:\\Users\\attar\\tasks\\orders.json", "r") as file:
            orders = json.load(file)
            print("Existing orders:", orders)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Orders file not found or invalid JSON.")
        orders = []

    new_order = {
        "customer_name": cust_name,
        "items": items,
        "total_amount": total_amount,
        "order_status": order_status
    }
    orders.append(new_order)

    with open("C:\\Users\\attar\\tasks\\orders.json", "w") as file:
        json.dump(orders, file, indent=4)

    view = input("Do you want to view all orders? (yes/no): ").lower()
    if view == "yes":       
        view_orders(orders)

if __name__ == "__main__":
    main()