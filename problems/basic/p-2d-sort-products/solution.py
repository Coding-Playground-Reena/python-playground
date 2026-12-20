# TODO: 在這裡開始寫你的程式
products = [["Laptop", 1200], ["Smartphone", 800], ["Tablet", 400], ["Headphones", 150]]
product_sort = sorted(products, key=lambda p : p[0])
price_sort = sorted(products, key=lambda p : p[1])

print("Sorted by product name:")
print(product_sort)
print("Sorted by product price:")
print(price_sort)
