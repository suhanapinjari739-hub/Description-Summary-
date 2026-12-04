import csv


# Step 1: Read orders from the CSV file.
def read_orders(filename):
    orders = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            # This converts column names into lowercase and removes extra spaces.
            order = {
                key.strip().lower(): value.strip()
                for key, value in row.items()
                if key is not None
            }

            orders.append(order)

    return orders


# This function calculates revenue and order counts by warehouse.
def calculate_summary(orders):
    shipped_revenue = {}
    pending_orders = {}
    cancelled_count = 0

    for order in orders:
        warehouse = order["warehouse"]
        status = order["status"].strip()

        # This creates an entry for each warehouse.
        shipped_revenue.setdefault(warehouse, 0)
        pending_orders.setdefault(warehouse, 0)

        # This adds revenue only for shipped orders.
        if status == "Shipped":
            quantity = int(order["quantity"])
            unit_price = float(order["unit_price"])
            shipped_revenue[warehouse] += quantity * unit_price

        # This counts pending orders.
        elif status == "Pending":
            pending_orders[warehouse] += 1

        # This counts cancelled orders.
        elif status == "Cancelled":
            cancelled_count += 1

    return shipped_revenue, pending_orders, cancelled_count


# This function creates the summary report.
def create_summary(shipped_revenue, pending_orders, cancelled_count):
    lines = ["Shipped revenue by warehouse:"]

    # This displays warehouse revenue in alphabetical order.
    for warehouse in sorted(shipped_revenue):
        lines.append(
            f"{warehouse}: Rs {shipped_revenue[warehouse]:g}"
        )

    # This finds the warehouse with the most pending orders.
    if pending_orders:
        warehouse = min(
            pending_orders,
            key=lambda name: (-pending_orders[name], name)
        )
        pending_count = pending_orders[warehouse]
    else:
        warehouse = "None"
        pending_count = 0

    lines.append(f"Orders cancelled: {cancelled_count}")
    lines.append(
        f"Warehouse with most pending orders: "
        f"{warehouse} ({pending_count})"
    )

    # This calculates the total shipped revenue.
    total_revenue = sum(shipped_revenue.values())
    lines.append(f"Total shipped revenue: Rs {total_revenue:g}")

    return lines


# This function prints and saves the summary.
def save_summary(lines):
    for line in lines:
        print(line)

    with open("summary.txt", "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


# This function runs the complete program.
def main():
    orders = read_orders("orders.csv")
    shipped_revenue, pending_orders, cancelled_count = calculate_summary(orders)
    summary = create_summary(
        shipped_revenue, pending_orders, cancelled_count
    )
    save_summary(summary)


# This starts the program.
if __name__ == "__main__":
    main()
