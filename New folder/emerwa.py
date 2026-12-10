emergency = False
traffic_jam = int(input("Cars waiting(0 to 100): "))

if emergency:
    print("EMERGENCY MODE: All lights red.")
elif traffic_jam >= 80:
    print("Main road: red | Side road: green")
elif traffic_jam >= 30:
    print("Main road: yellow | Side road: red")
else:
    print("Main road: green | Side road: red")