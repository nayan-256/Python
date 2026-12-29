try:
    order_value = float(input("Please enter the order value:(in Rs) "))
    delivery_dist = float(input("Please enter the delivery distance:(in km) "))
except ValueError:
    print("Invalid input. Please enter valid numbers.")
    exit()

if order_value >= 500:
    print("Delivery fee is free")
else:
    if delivery_dist <= 5:
        delivery_fee = 30
    else:
        delivery_fee = 60

    print(f"The item total is Rs {order_value}.\nDelivery fee is Rs {delivery_fee}.\nThe final payable amount is Rs {order_value + delivery_fee}.")
