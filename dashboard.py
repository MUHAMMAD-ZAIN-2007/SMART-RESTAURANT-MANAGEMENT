
order_history = []

def save_order(customer, order, total):
    order_history.append({
        "customer": customer.copy(),
        "order": order.copy(),
        "total": total
    })

def view_dashboard():

    print("\n" + "=" * 40)
    print("       RESTAURANT DASHBOARD")
    print("=" * 40)

    total_orders = len(order_history)
    total_revenue = 0
    total_quantity = 0
    item_sales = {}

    for record in order_history:
        total_revenue += record["total"]

        for item, quantity in record["order"].items():
            total_quantity += quantity
            item_sales[item] = item_sales.get(item, 0) + quantity

    if total_orders == 0:
        print("No Orders Available!")
        return

    most_ordered = max(item_sales, key=item_sales.get)

    average = total_revenue / total_orders

    print("Total Orders:", total_orders)
    print("Total Revenue:", round(total_revenue, 2))
    print("Total Items Sold:", total_quantity)
    print("Most Ordered Item:", most_ordered)
    print("Average Order Value:", round(average, 2))

    print("=" * 40)
