import random

weather = ["Sunny", "Rainy", "Cloudy", "Stormy", "Snowy", "Windy", "Foggy"]
today = random.choice(weather)

print("Todays weather: ", today)

if today == "Sunny":
    print("Wear sunglasses.")
elif today == "Rainy":
    print("Take an umbrella.")
elif today == "Cloudy":
    print("A jacket might be useful.")
elif today == "Stormy":
    print("Stay indoors if possible.")
elif today == "Snowy":
    print("Dont forget your gloves and boats.")
elif today == "Windy":
    print("Hold onto your hat,")
elif today == "Foggy":
    print("Drive safe visibility is low.")