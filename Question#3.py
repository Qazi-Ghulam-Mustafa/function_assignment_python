#  Shopping Cart Total
# Topics: Lists, Loops & Functions
# Write calculate_cart_total(prices) to return the sum of a list of item prices. Also write apply_discount(total,
# percentage) to return the price after discount. Get multiple prices from the user


def calculate_total(prices):
    total=0
    for price in prices:
        total += price
    return total

def discount_apply(total,percentage):
    discount_price=(total*percentage)/100
    final_price=total-discount_price
    return final_price


priceList=[]

number_of_items=int(input("How many items do you want to add?  "))

for i in range(number_of_items):
    price=float(input(f"Enter the price of product :{i+1} "))
    priceList.append(price)


total=calculate_total(priceList)

discount = float(input("Enter the discount percentage "))

final_price = discount_apply(total,discount)

print("\n ==============  Shopping Cart Bill =================")
print("Product Prices: ",priceList)
print("Total : ",total)
print("Discount",discount)
print("Final Price after discount : ",round(final_price,2),"rs")


