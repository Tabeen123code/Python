print("===Cordinate Navigator===\n")

school = (10, 20)
library = (25, 15)
stadium = (40, 30)

print("School X: ", school[0])
print("School Y: ", school[1])
print("Last cordinate value: ", school[-1])

location = ("Dhaka", 23.81, 90.41, "Bangladesh")
print("Slicing Location[:2]: ", location[:2])
print("Slicing Location[1:]: ", location[1:])

locations = (
    (10, 20), 
    (25, 15), 
    (40, 30), 
    (50, 35)
)

print("\nFirst Location: ", locations[0])
print("Last Location: ", locations[-1])

print("\nAll Locations: ")

for x, y in locations:
    print("X: ", x, "Y:", y)

target = (25, 15)
exists = target in locations
print(f"\nIs {target} available?", exists)