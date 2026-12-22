menu_item = {
    "Burger": 450,
    "Pizza": 1200,
    "Zinger": 550,
    "Fries": 250,
    "Sandwich": 350,
    "Cold Drink": 100,
    "Tea": 80
}

def view_menu():
    print("\n" + "=" * 40)
    print("          RESTAURANT MENU")
    print("=" * 40)
    print(f"{'Food Item':<25} {'Price':>10}")
    print("-" * 40)

    for item, price in menu_item.items():
        print(f"{item:<25} Rs. {price:>7}")

    print("=" * 40)
