
from menu import menu_item

order = {}

def place_order():
    while True:
        food_item = input("Enter Food Item (or done): ").strip().capitalize()

        if food_item == "Done":
            break

        if food_item in menu_item:
            quantity = int(input("Enter Quantity: "))

            if quantity > 0:
                order[food_item] = order.get(food_item, 0) + quantity
                print("Item Added Successfully!")
            else:
                print("Quantity must be greater than zero.")

        else:
            print("Item Not Available!")

    return order
