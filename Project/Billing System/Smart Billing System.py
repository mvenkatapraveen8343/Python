def calculate_bill(*prices, **options):
    total = sum(prices)

    discount = options.get("discount", 0)
    tax = options.get("tax", 0)

    total -= total * (discount/100) # Apply discount

    total += total * (tax/100) # Apply tax

    return round(total, 2)

print(calculate_bill(100, 200, 300))
print(calculate_bill(100, 200, 300, discount=10))
print(calculate_bill(100, 200, 300, tax=5))
print(calculate_bill(100, 200, 300, discount=10, tax=5))
