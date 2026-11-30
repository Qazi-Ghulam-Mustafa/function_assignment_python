# Task 06 : Product Price Lookup
# Topics: Dictionaries & Functions
# Create a product-price dictionary. Write get_product_price(products, product_name) to return the
# requested price or a message if the product is not found. Allow repeated searches until the user exits


def get_product_price(products, product_name):
    price = products.get(product_name.lower())

    if price is not None:
        return f"{product_name.capitalize()} price is Rs. {price}"
    else:
        return f"{product_name.capitalize()} not found!"


# Product dictionary
products = {
    "laptop": 150000,
    "mobile": 80000,
    "headphones": 5000,
    "keyboard": 3000,
    "mouse": 1500
}


# Search products repeatedly
while True:
    product_name = input("\nEnter product name (or 0 to stop): ").strip()

    if product_name.lower() == "0":
        print("Thank you for using Product Price Lookup!")
        break

    result = get_product_price(products, product_name)

    print(result)
