
from menu import menu_item
from food_ordering import order

def generate_bill(customer):

    if not order:
        print("No Order Available!")
        return 0

    subtotal = 0

    print("\n" + "=" * 50)
    print("              CUSTOMER BILL")
    print("=" * 50)

    print("Customer:", customer["name"])
    print("Table:", customer["table"])

    print("-" * 50)
    print(f"{'Item':<15} {'Qty':<5} {'Price':<10} {'Total'}")
    print("-" * 50)

    for item, quantity in order.items():
        price = menu_item[item]
        total = price * quantity
        subtotal += total

        print(f"{item:<15} {quantity:<5} {price:<10} {total}")

    tax = subtotal * 0.05
    grand_total = subtotal + tax

    print("-" * 50)
    print(f"Subtotal: Rs. {subtotal}")
    print(f"Service Tax (5%): Rs. {tax:.2f}")
    print(f"Grand Total: Rs. {grand_total:.2f}")
    print("=" * 50)

    return grand_total
