temp = float(input("Whats the temperature(C'): "))
peo = int(input("How many people are there in the room: "))

if temp>25:
    if peo>5:
        print("Max AC: Crowded room.")
    else:
        print("Eco AC:")
elif temp<18:
    print("Heater on:")