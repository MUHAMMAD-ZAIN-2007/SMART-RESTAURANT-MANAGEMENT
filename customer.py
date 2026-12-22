
customer = {}

def register_customer():
    global customer

    print("\n--- CUSTOMER REGISTRATION ---")

    name = input("Enter Customer Name: ").strip().title()

    while True:
        contact = input("Enter Contact Number: ").strip()

        if len(contact) == 11 and contact.isdigit():
            print("Valid Contact Number!")
            break

        else:
            print("Invalid Number! Enter exactly 11 digits.")

    table = input("Enter Table Number: ").strip()

    customer = {
        "name": name,
        "contact": contact,
        "table": table
    }

    print("\nCustomer Registered Successfully!")

    return customer
