def calculate_total_sales(sales_data):
    total = 0
    for item in sales_data:
        total += item["price"] * item["quantity"]
    return total


# Example dataset
sales = [
    {"item": "Pen", "price": 20, "quantity": 3},
    {"item": "Book", "price": 200, "quantity": 2},
    {"item": "Bag", "price": 800, "quantity": 1}
]

# Calculate total
print("Total Revenue:", calculate_total_sales(sales))
