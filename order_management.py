
from food_ordering import order
from menu import menu_item

def view_order():
    print("\n--- CURRENT ORDER ---")

    if not order:
        print("No Items in Order!")
        return

    for item, quantity in order.items():
        print(f"{item:<20} x {quantity}")

def add_item():
    food_item = input("Enter Food Item: ").strip().capitalize()

    if food_item in menu_item:
        quantity = int(input("Enter Quantity: "))

        if quantity > 0:
            order[food_item] = order.get(food_item, 0) + quantity
            print("Item Added Successfully!")
        else:
            print("Invalid Quantity!")
    else:
        print("Item Not Available!")

def remove_item():
    food_item = input("Enter Item to Remove: ").strip().capitalize()

    if food_item in order:
        del order[food_item]
        print("Item Removed Successfully!")
    else:
        print("Item Not Found!")

def update_quantity():
    food_item = input("Enter Item Name: ").strip().capitalize()

    if food_item in order:
        quantity = int(input("Enter New Quantity: "))

        if quantity > 0:
            order[food_item] = quantity
            print("Quantity Updated!")
        else:
            print("Invalid Quantity!")
    else:
        print("Item Not Found!")
