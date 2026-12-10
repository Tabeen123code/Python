backpack = ["Map", "Compass", "Sandwich"]

backpack.append("magic wand")
backpack.remove("Sandwich")

backpack.insert(0, "healing potion")

print("Final items remaining: ")
for item in backpack:
    print("-", item)