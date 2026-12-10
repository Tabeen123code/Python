print("===Trip Packing Checker===\n")

study_items = ("Notebook", "Pen", "Book")
travel_items = ("Map", "Water", "Snacks")
gear_items = ("Flashlight", "Camera", "Charger")

tripbag = (study_items, travel_items, gear_items)

print("Study items: ")
item1, item2, item3 = study_items
print(item1)
print(item2)
print(item3)

print("Travel items: ")
t1, t2, t3 = travel_items
print(t1)
print(t2)
print(t3)

is_water_packed = "Water" in travel_items
is_umbrella_packed = "Umbrella" in travel_items or "Umbrella" in study_items

print("Is water packed? ", is_water_packed)
print("Is umbrella packed? ", is_umbrella_packed)

extra_items = ("hat", "sunglasses")
final_items = study_items + extra_items

print("Final items: ")
for item in final_items:
    print(item)