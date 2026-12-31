import json

class Order:
    _id_counter = 1
    def __init__(self, customer_name, items=None, total_amount=0.0, status="Pending", order_id=None):
        if order_id is None:
            self.order_id = f"O{Order._id_counter:03d}"
            Order._id_counter += 1
        else:
            self.order_id = order_id
            try:
                numeric_part = int(order_id.lstrip("O"))
                if numeric_part >= Order._id_counter:
                    Order._id_counter = numeric_part + 1
            except ValueError:
                pass
        self.customer_name = customer_name
        self.items = items if items is not None else []
        self.total_amount = float(total_amount)
        self.status = status

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_name": self.customer_name,
            "items": self.items,
            "total_amount": self.total_amount,
            "status": self.status,
        }

    def display_row(self):
        item_count = len(self.items)
        if self.status.strip().lower() == "delivered":
            status_label = f"[DELIVERED]"
            print(f"* {self.order_id:<8} | {self.customer_name:<16} | {item_count:<10} | {self.total_amount:<12.2f} | {status_label}")
        else:
            print(f"  {self.order_id:<8} | {self.customer_name:<16} | {item_count:<10} | {self.total_amount:<12.2f} | {self.status}")

def load_orders(filename="orders.json"):
    orders = {}
    try:
        with open(filename, mode="r", encoding="utf-8") as file:
            data = json.load(file)
            for row in data:
                order = Order(
                    customer_name=row["customer_name"],
                    items=row.get("items", []),
                    total_amount=row.get("total_amount", 0.0),
                    status=row.get("status", "Pending"),
                    order_id=row["order_id"],
                )
                orders[order.order_id] = order
        print(f"Loaded {len(orders)} existing order(s) from {filename}.")
    except FileNotFoundError:
        print(f"Notice: '{filename}' not found. Starting with an empty order list.")
    except (json.JSONDecodeError, KeyError, ValueError):
        print(f"Warning: '{filename}' is empty or invalid. Starting with an empty order list.")
    return orders

def save_orders(orders, filename="orders.json"):
    try:
        with open(filename, mode="w", encoding="utf-8") as file:
            json.dump([order.to_dict() for order in orders.values()], file, indent=4)
    except OSError as e:
        print(f"Error saving orders to '{filename}': {e}")

def view_all_orders(orders):
    if not orders:
        print("\nNo orders found.")
        return

    header = f"  {'Order ID':<8} | {'Customer Name':<16} | {'Item Count':<10} | {'Total Amount':<12} | {'Status'}"
    print("\n" + "-" * len(header))
    print(header)
    print("-" * len(header))
    for order in orders.values():
        order.display_row()
    print("-" * len(header))

def main():
    filename = "orders.json"
    orders = load_orders(filename)

    print("\nWelcome to the Food Delivery Management System!")

    while True:
        print("\n--- Main Menu ---")
        print("1. Place New Order")
        print("2. View All Orders")
        print("3. Search Order by ID")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            customer_name = input("Enter customer name: ").strip()
            if not customer_name:
                print("Error: Customer name cannot be empty.")
                continue

            raw_items = input("Enter items (comma-separated): ").strip()
            items = [item.strip() for item in raw_items.split(",") if item.strip()]
            if not items:
                print("Error: Please enter at least one item.")
                continue

            try:
                total_amount = float(input("Enter total amount: ").strip())
                if total_amount < 0:
                    print("Error: Total amount cannot be negative.")
                    continue
            except ValueError:
                print("Error: Invalid input. Please enter a numeric total amount.")
                continue

            new_order = Order(
                customer_name=customer_name,
                items=items,
                total_amount=total_amount,
            )
            orders[new_order.order_id] = new_order
            save_orders(orders, filename)
            print(f"Order placed successfully! Your Order ID: {new_order.order_id}")

        elif choice == "2":
            view_all_orders(orders)

        elif choice == "3":
            search_id = input("Enter Order ID to search (e.g., O001): ").strip().upper()
            if not search_id:
                print("Error: Order ID cannot be empty.")
                continue
            if search_id in orders:
                header = f"  {'Order ID':<8} | {'Customer Name':<16} | {'Item Count':<10} | {'Total Amount':<12} | {'Status'}"
                print("\n" + "-" * len(header))
                print(header)
                print("-" * len(header))
                orders[search_id].display_row()
                print("-" * len(header))
                print(f"Items: {', '.join(orders[search_id].items)}")
            else:
                print(f"No order found with ID: {search_id}")
        elif choice == "4":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")

if __name__ == "__main__":
    main()