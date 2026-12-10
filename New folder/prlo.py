buy_price = float(input("Enter your Buying Price: "))
sell_amount = float(input("Enter your Selling Amount: "))

if sell_amount > buy_price:
    profit = sell_amount - buy_price
    print(f"Your profit is : {profit}")
else:
    loss = buy_price - sell_amount
    print(f"Your loss is : {loss}")
