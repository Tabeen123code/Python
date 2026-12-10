def tip_calculator(bill_amount, tip_percentage):
    tip = bill_amount * (tip_percentage / 100)
    total = bill_amount + tip
    print("Total bill: ", total)

tip_calculator(100, 20)




def travel_time(distance, speed):
    time = distance / speed
    print("Travel time (hours): ", time)

d = int(input("Enter a distance: "))
s = int(input("Enter speed: "))
travel_time(d, s)




def currency_converter(amount, rate):
    converted_amount = amount * rate
    print("Converted amount: ", converted_amount)

amount = int(input("Enter a amount: "))
rate = float(input("Enter exchange rate: "))
currency_converter(amount, rate)