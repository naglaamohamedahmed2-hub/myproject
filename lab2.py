products = [
    {"name": "Mouse", "price": 300, "in_stock": True},
    {"name": "Keyboard", "price": 500, "in_stock": True},
    {"name": "USB-C Cable", "price": 180, "in_stock": False},
    {"name": "Airpods", "price": 600, "in_stock": True},
    {"name": "Headphone", "price": 400, "in_stock": True}
]

def describe(product):
    price = product["price"]
    if price < 200:
        price_tier = "cheap"
    elif price <= 400:
        price_tier = "mid"
    else:
        price_tier = "expensive"
    
    status = "In Stock" if product["in_stock"] else "Out of Stock"
    
    return f"Product: {product['name']} | Price: ${price} ({price_tier}) | Status: {status}"

def total_value(products_list):
    total = 0
    for product in products_list:
        total += product["price"]
    return total

def count_in_stock(products_list):
    count = 0
    for product in products_list:
        if product["in_stock"]:
            count += 1
    return count

for p in products:
    print(describe(p))

print(f"Total Catalog Value: ${total_value(products)}")
print(f"Available Items in Stock: {count_in_stock(products)}")

stock_count = 3
while stock_count >= 0:
    print(f"Current stock count: {stock_count}")
    stock_count -= 1