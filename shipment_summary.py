import csv

# Step 1: Read the CSV file and calculate warehouse-wise results
def analyze_orders(filename):
    shipped_revenue = {}
    pending_orders = {}
    cancelled_orders = 0

    # Read orders from the CSV file
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        # Process each order in the file
        for row in reader:
            warehouse = row["warehouse"]
            status = row["status"].strip().capitalize()

            # Create dictionary entries for each warehouse
            if warehouse not in shipped_revenue:
                shipped_revenue[warehouse] = 0.0
                pending_orders[warehouse] = 0

            # Calculate revenue only for shipped orders
            if status == "Shipped":
                quantity = int(row["quantity"])
                unit_price = float(row["unit_price"])
                shipped_revenue[warehouse] += quantity * unit_price

            # Count pending orders warehouse-wise
            elif status == "Pending":
                pending_orders[warehouse] += 1

            # Count cancelled orders
            elif status == "Cancelled":
                cancelled_orders += 1

    return shipped_revenue, pending_orders, cancelled_orders


# Step 2: Find the warehouse with the most pending orders
def find_most_pending(pending_orders):
    if not pending_orders:
        return "None", 0

    warehouse = max(
        pending_orders,
        key=pending_orders.get
    )

    return warehouse, pending_orders[warehouse]


# Step 3: Generate the summary lines
def generate_summary(shipped_revenue, pending_orders, cancelled_orders):
    lines = []

    # Add the shipped revenue heading
    lines.append("Shipped revenue by warehouse:")

    # Add revenue in alphabetical order by warehouse
    for warehouse in sorted(shipped_revenue):
        revenue = shipped_revenue[warehouse]
        lines.append(f"{warehouse}: Rs {revenue:.2f}")

    # Add the total number of cancelled orders
    lines.append(f"Orders cancelled: {cancelled_orders}")

    # Find and display the warehouse with the most pending orders
    warehouse, count = find_most_pending(pending_orders)
    lines.append(
        f"Warehouse with most pending orders: {warehouse} ({count})"
    )

    # Calculate total shipped revenue
    total_revenue = sum(shipped_revenue.values())
    lines.append(f"Total shipped revenue: Rs {total_revenue:.2f}")

    return lines


# Step 4: Print the summary on the screen
def print_summary(lines):
    for line in lines:
        print(line)


# Step 5: Save the summary to summary.txt
def save_summary(lines, filename="summary.txt"):
    with open(filename, mode="w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


# Step 6: Run the program
def main():
    shipped_revenue, pending_orders, cancelled_orders = analyze_orders(
        "orders.csv"
    )

    # Generate the final summary
    summary_lines = generate_summary(
        shipped_revenue,
        pending_orders,
        cancelled_orders
    )

    # Print and save the same summary
    print_summary(summary_lines)
    save_summary(summary_lines)


# Step 7: Start the program when this file is run directly
if __name__ == "__main__":
    main()
