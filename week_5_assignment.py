def add_product(products, prices, new_product, new_price):
    products.append(new_product)
    prices.append(new_price)

def remove_product(products, prices, product_to_remove):
    if product_to_remove in products:
        index = products.index(product_to_remove)
        products.pop(index)
        prices.pop(index)
        return True
    else:
        return False

def get_most_valuable(products, prices, count):
    temp_products = products.copy()
    temp_prices = prices.copy()
    top_product = []
    for i in range(min(count, len(temp_prices))):
        max_index = 0
        for j in range(1, len(temp_prices)):
            if temp_prices[j] > temp_prices[max_index]:
                max_index = j
        top_product.append(temp_products[max_index])
        temp_products.pop(max_index)
        temp_prices.pop(max_index)
    return top_product

def manage_inventory(initial_products, initial_prices, new_product_data, product_to_remove, top_count):
    products = initial_products.copy()
    prices = initial_prices.copy()
    add_product(products, prices, new_product_data[0], new_product_data[1])
    remove_product(products, prices, product_to_remove)
    top_products = get_most_valuable(products, prices, top_count)
    return products, top_products

products = ["Watch", "Ring", "Bag", "Scarf", "Pen"]
prices = [5500.00, 7200.00, 3100.00, 800.00, 1200.00]
new_product = ["Statue", 6800.00]
remove_name = "Scarf"
count = 3

final_products, top_list = manage_inventory(products, prices, new_product, remove_name, count)

print("Final products:", final_products)
print("Top list:", top_list)