
from menu import view_menu
from customer import register_customer
from food_ordering import order, place_order
from order_management import (
    view_order,
    add_item,
    remove_item,
    update_quantity
)
from billing import generate_bill
from dashboard import save_order, view_dashboard

current_customer = {}

while True:

    print("\n" + "=" * 40)
    print("   SMART RESTAURANT MANAGEMENT")
    print("=" * 40)

    print("1. View Restaurant Menu")
    print("2. Register Customer")
    print("3. Place New Order")
    print("4. View Current Order")
    print("5. Add More Items")
    print("6. Remove Item")
    print("7. Update Item Quantity")
    print("8. Generate Customer Bill")
    print("9. View Restaurant Dashboard")
    print("10. Exit")

    print("=" * 40)

    choice = input("Enter Your Choice: ")

    if choice == "1":
        view_menu()

    elif choice == "2":
        current_customer = register_customer()
        order.clear()

    elif choice == "3":
        if current_customer:
            place_order()
        else:
            print("Please Register Customer First!")

    elif choice == "4":
        view_order()

    elif choice == "5":
        add_item()

    elif choice == "6":
        remove_item()

    elif choice == "7":
        update_quantity()

    elif choice == "8":
        if current_customer:
            total = generate_bill(current_customer)

            if total > 0:
                save_order(current_customer, order, total)
                order.clear()
                current_customer = {}
        else:
            print("Please Register Customer First!")

    elif choice == "9":
        view_dashboard()

    elif choice == "10":
        print("Thank You for Visiting!")
        break

    else:
        print("Invalid Choice! Try Again.")



