hours = int(input("Enter number of hours: "))
minutes = int(input("Enter minutes per hour: "))

for hour in range(1, hours + 1):
    for minute in range(1, minutes + 1):

        print("Hour:", hour, "Minute:", minute)

    print()