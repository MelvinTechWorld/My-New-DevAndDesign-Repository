petShop = {
    "animals": {
        "dogs": {"Labrador": 3, "Beagle": 2, "Poodle": 1, "Mastiff": 5},
        "cats": {"Persian": 2, "Siamese": 1, "Maine Coon": 2},
        "fish": {"Goldfish": 12, "Angelfish": 5, "Betta": 3},
        "birds": {"Parakeet": 4, "Canary": 3, "Cockatiel": 7}
    },
    "supplies": {
        "food": {"Dog Food": 20, "Cat Food": 9, "Fish Food": 25},
        "toys": {"Dog Toys": 30, "Cat Toys": 20},
        "habitats": {"Aquariums": 5, "Cat Trees": 8, "Dog Beds": 7}
    },
}

def sell_item():
    print("\n--- TASK 1: RECORD A SALE ---")

    print("Supply categories:", list(petShop["supplies"].keys()))
    category = input("Enter category (food/toys/habitats): ").strip().lower()

    if category not in petShop["supplies"]:
        print("❌ Invalid category.")
        return

    print("Avail/klktable items:", list(petShop["supplies"][category].keys()))
    item = input("Enter item name exactly as shown: ").strip()

    if item not in petShop["supplies"][category]:
        print("❌ Item not found.")
        return

    try:
        qty_sold = int(input("Enter quantity sold: "))
        if qty_sold <= 0:
            print("❌ Quantity must be greater than 0.")
            return
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    available = petShop["supplies"][category][item]

    if qty_sold > available:
        print(f"❌ Not enough stock. Available: {available}")
        return

    # ✅ Update stock (subtract)
    petShop["supplies"][category][item] -= qty_sold

    # ✅ Print after sale
    print(f"\n✅ Sold {qty_sold} {item}(s).")
    print(f"Remaining {item}: {petShop['supplies'][category][item]}")

    print("\nUpdated Inventory:")
    print(petShop["supplies"])

# sell_item()

def low_stock_list():
    print("\n--- TASK 2: LOW STOCK SHOPPING LIST (Less than 10) ---")

    for category, items in petShop["supplies"].items():
        for item_name, qty in items.items():
            if qty < 10:
                print(f"{item_name} ({category}) - {qty} left")

# low_stock_list()

def animal_most_variety():
    print("\n--- TASK 3: ANIMAL TYPE WITH MOST VARIETY ---")

    best_animal = None
    best_score = -1

    for animal_type, breeds in petShop["animals"].items():
        breeds_count = len(breeds)
        headcount = sum(breeds.values())

        score = breeds_count + headcount  # combined score

        print(f"{animal_type.title()} -> Breeds: {breeds_count}, Headcount: {headcount}, Score: {score}")

        if score > best_score:
            best_score = score
            best_animal = animal_type

    print(f"\n✅ Animal type with the most variety is: {best_animal.title()}")

# animal_most_variety()

while True:
    print("\n====== PET SHOP INVENTORY MENU ======")
    print("1. Task 1 - Record a sale")
    print("2. Task 2 - Show low stock supplies (<10)")
    print("3. Task 3 - Animal type with most variety")
    print("4. Exit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        sell_item()
    elif choice == "2":
        low_stock_list()
    elif choice == "3":
        animal_most_variety()
    elif choice == "4":
        print("Goodbye 👋")
        break
    else:
        print("❌ Invalid option. Please enter 1-4.")
