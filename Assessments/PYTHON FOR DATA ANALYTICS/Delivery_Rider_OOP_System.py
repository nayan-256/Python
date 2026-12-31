import csv
import os

class Rider:
    def __init__(self, rider_id, name, status="Available", total_deliveries=0):
        self.rider_id = rider_id
        self.name = name
        self.status = status
        self.total_deliveries = int(total_deliveries)

    def assign_order(self, order_id):
        if self.status != "Available":
            print(f"Cannot assign: Rider {self.name} (ID: {self.rider_id}) is currently '{self.status}'.")
            return
        self.status = "On Delivery"
        print(f"Confirmation: Order '{order_id}' assigned to {self.name} (ID: {self.rider_id}).")

    def complete_delivery(self):
        if self.status != "On Delivery":
            print(f"Cannot complete: Rider {self.name} (ID: {self.rider_id}) is not on a delivery.")
            return
        self.total_deliveries += 1
        self.status = "Available"
        print(f"Confirmation: {self.name} (ID: {self.rider_id}) completed delivery. Total deliveries: {self.total_deliveries}.")

    def display_info(self):
        print(f"ID: {self.rider_id} | Name: {self.name} | Status: {self.status} | Total Deliveries: {self.total_deliveries}")


def load_riders(filename="riders.csv"):
    riders = {}
    if os.path.exists(filename):
        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                rider = Rider(
                    rider_id=row["rider_id"],
                    name=row["name"],
                    status=row["status"],
                    total_deliveries=int(row["total_deliveries"]),
                )
                riders[rider.rider_id] = rider
        print(f"Loaded {len(riders)} rider(s) from {filename}.")
    else:
        default_riders = [
            Rider("R001", "ABCD"),
            Rider("R002", "EFGH"),
            Rider("R003", "IJKL"),
        ]
        for r in default_riders:
            riders[r.rider_id] = r
        print("Initialized default riders.")
    return riders


def save_riders(riders, filename="riders.csv"):
    fieldnames = ["rider_id", "name", "status", "total_deliveries"]
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for rider in riders.values():
            writer.writerow({
                "rider_id": rider.rider_id,
                "name": rider.name,
                "status": rider.status,
                "total_deliveries": rider.total_deliveries,
            })
    print(f"All rider data saved to {filename}.")


def main():
    filename = "riders.csv"
    riders = load_riders(filename)

    while True:
        print("\n--- Delivery Rider Management Menu ---")
        print("1. View all riders")
        print("2. Assign an order to a rider")
        print("3. Complete a delivery")
        print("4. Save & Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            print("\n--- Current Riders ---")
            for rider in riders.values():
                rider.display_info()

        elif choice == "2":
            rider_id = input("Enter Rider ID (e.g., R001): ").strip().upper()
            if rider_id in riders:
                order_id = input("Enter Order ID: ").strip()
                if order_id:
                    riders[rider_id].assign_order(order_id)
                else:
                    print("Order ID cannot be empty.")
            else:
                print(f"Rider ID '{rider_id}' not found.")

        elif choice == "3":
            rider_id = input("Enter Rider ID (e.g., R001): ").strip().upper()
            if rider_id in riders:
                riders[rider_id].complete_delivery()
            else:
                print(f"Rider ID '{rider_id}' not found.")

        elif choice == "4":
            save_riders(riders, filename)
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
