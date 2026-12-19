def calculate_total(cart):
    total = sum(cart)
    if total >= 1000:
        total *= 0.9
    elif total >= 500:
        total *= 0.95
    return f"{total:.2f}"


cart1 = [100, 200, 150]
cart2 = [300, 250, 100]
cart3 = [500, 600, 200]
print("Final price (cart1):", calculate_total(cart1))
print("Final price (cart2):", calculate_total(cart2))
print("Final price (cart3):", calculate_total(cart3))
