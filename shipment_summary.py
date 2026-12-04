import csv


# Read the order file and calculate the totals for each warehouse.
def calculate_summary(filename):
    shipped_revenue = {}
    pending_orders = {}
    cancelled_orders = 0

    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for order in reader:
            warehouse = order["warehouse"]
            status = order["status"].strip().capitalize()

            if warehouse not in shipped_revenue:
                shipped_revenue[warehouse] = 0
                pending_orders[warehouse] = 0

            if status == "Shipped":
                quantity = int(order["quantity"])
                unit_price = float(order["unit_price"])
                shipped_revenue[warehouse] += quantity * unit_price
            elif status == "Pending":
                pending_orders[warehouse] += 1
            elif status == "Cancelled":
                cancelled_orders += 1

    return shipped_revenue, pending_orders, cancelled_orders


# Find the warehouse with the highest number of pending orders.
def find_most_pending(pending_orders):
    if not pending_orders:
        return "None", 0

    warehouse = max(pending_orders, key=pending_orders.get)
    return warehouse, pending_orders[warehouse]


# Prepare the summary lines in alphabetical order by warehouse.
def create_summary(shipped_revenue, pending_orders, cancelled_orders):
    lines = ["Shipped revenue by warehouse:"]
    total_revenue = sum(shipped_revenue.values())

    for warehouse in sorted(shipped_revenue):
        revenue = shipped_revenue[warehouse]
        lines.append(f"{warehouse}: Rs {revenue:g}")

    lines.append(f"Orders cancelled: {cancelled_orders}")

    warehouse, count = find_most_pending(pending_orders)
    lines.append(
        f"Warehouse with most pending orders: {warehouse} ({count})"
    )

    lines.append(f"Total shipped revenue: Rs {total_revenue:g}")
    return lines


# Save the summary to a text file.
def save_summary(lines, filename):
    with open(filename, mode="w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


# Run the calculations and print the summary.
def main():
    shipped_revenue, pending_orders, cancelled_orders = calculate_summary(
        "orders.csv"
    )

    lines = create_summary(
        shipped_revenue, pending_orders, cancelled_orders
    )

    for line in lines:
        print(line)

    save_summary(lines, "summary.txt")


# Start the program when this file is run.
if __name__ == "__main__":
    main()
