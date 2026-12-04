import csv


# Step 1: Read orders from the CSV file.
def read_orders(filename):
    orders = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        # This checks whether the CSV file has column headings.
        if reader.fieldnames is None:
            raise ValueError("The CSV file is empty or has no headings.")

        # This cleans the column names.
        reader.fieldnames = [
            name.strip().lower() for name in reader.fieldnames
        ]

        # This reads each order from the CSV file.
        for row in reader:
            order = {
                key.strip().lower(): value.strip()
                for key, value in row.items()
                if key is not None and value is not None
            }

            # This checks whether all required columns are available.
            required_columns = [
                "order_id", "warehouse", "item",
                "quantity", "unit_price", "status"
            ]

            for column in required_columns:
                if column not in order:
                    raise ValueError(
                        f"Missing column '{column}' in orders.csv. "
                        f"Found columns: {list(order.keys())}"
                    )

            orders.append(order)

    return orders


# Step 2: Calculate revenue and count orders by warehouse.
def calculate_summary(orders):
    shipped_revenue = {}
    pending_orders = {}
    cancelled_count = 0

    # This processes every order.
    for order in orders:
        warehouse = order["warehouse"]
        status = order["status"].strip().capitalize()

        # This creates an entry for each warehouse.
        shipped_revenue.setdefault(warehouse, 0)
        pending_orders.setdefault(warehouse, 0)

        # This calculates revenue only for shipped orders.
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


# Step 3: Find the warehouse with the most pending orders.
def find_most_pending(pending_orders):
    if not pending_orders:
        return "None", 0

    warehouse = min(
        pending_orders,
        key=lambda name: (-pending_orders[name], name)
    )

    return warehouse, pending_orders[warehouse]


# Step 4: Calculate total shipped revenue.
def calculate_total(shipped_revenue):
    return sum(shipped_revenue.values())


# Step 5: Create the summary report.
def create_summary(shipped_revenue, pending_orders, cancelled_count):
    lines = ["Shipped revenue by warehouse:"]

    # This displays revenue in alphabetical order.
    for warehouse in sorted(shipped_revenue):
        lines.append(
            f"{warehouse}: Rs {shipped_revenue[warehouse]:g}"
        )

    # This finds the warehouse with the most pending orders.
    warehouse, count = find_most_pending(pending_orders)

    lines.append(f"Orders cancelled: {cancelled_count}")

    lines.append(
        f"Warehouse with most pending orders: {warehouse} ({count})"
    )

    # This adds the total shipped revenue.
    lines.append(
        f"Total shipped revenue: Rs {calculate_total(shipped_revenue):g}"
    )

    return lines


# Step 6: Print and save the summary report.
def save_summary(summary):
    # This prints each line of the summary.
    for line in summary:
        print(line)

    # This saves the summary in summary.txt.
    with open("summary.txt", "w", encoding="utf-8") as file:
        for line in summary:
            file.write(line + "\n")


# Step 7: Run the complete program.
def main():
    orders = read_orders("orders.csv")

    shipped_revenue, pending_orders, cancelled_count = (
        calculate_summary(orders)
    )

    summary = create_summary(
        shipped_revenue,
        pending_orders,
        cancelled_count
    )

    save_summary(summary)


# Step 8: Start the program.
if __name__ == "__main__":
    main()
