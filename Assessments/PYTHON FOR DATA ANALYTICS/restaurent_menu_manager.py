dict = {"manturian":{"price": 250, "category":"veg"},"noodles":{"price": 300, "category": "veg"},"idli":{"price": 350, "category": "veg"},
        "chicken":{"price": 400, "category": "non-veg"},"fish":{"price": 450, "category": "non-veg"},"pasta":{"price": 500, "category": "veg"}}

def display_menu():
    print("Welcome to the Restaurant Menu Manager!")
    print("Here is the menu:")
    for i, (key, value) in enumerate(dict.items()):
        print(f"{i+1}.{key.capitalize()}")

def sort_menu_by_category():
    dict1 = sorted(dict.items(), key=lambda x: x[1]['category'])
    print("\nMenu sorted by category:")
    for i, (key, value) in enumerate(dict1):
        print(f"{i+1}.{key.capitalize()} - {value['category'].capitalize()}")

def search_item():
    item_name = input("Enter the item name to search: ").lower()
    if item_name in dict:
        print(f"{item_name.capitalize()} is available in the menu.")
        print(f"Price: Rs {dict[item_name]['price']}, Category: {dict[item_name]['category'].capitalize()}")
    else:
        print(f"{item_name.capitalize()} is not available in the menu.")

def main():
    while True:
        print("\nMenu Options:")
        print("1. Display Menu")
        print("2. Sort Menu by Category")
        print("3. Search Item")
        print("0. Exit")

        choice = input("Enter your choice (0-3): ")

        if choice == '1':
            display_menu()
        elif choice == '2':
            sort_menu_by_category()
        elif choice == '3':
            search_item()
        elif choice == '0':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()  