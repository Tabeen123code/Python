school = (10, 20)
library = (25, 15)
stadium = (40, 30)

print("School: ", school)
print("School X: ", school[0])
print("School Y: ", school[1])
print("Last Cordinate: ", school[-1])




location = ("Dhaka", 23.81, 90.41, "Bangladesh")

print("First two values: ", location[:2])
print("Country Location and Coordinates: ", location[1:])

locations = (
    (10, 20), 
    (25, 15), 
    (40, 30)
)

print("First Location: ", locations[0])
print("First X locations: ", locations[0][0])




for x, y in locations:
    print("X: ", x, "Y: ", y)

print("Number of values in location: ", len(location))
print("Is Bangladesh included?: ", "Bangladesh" in location)




school = (10, 20)

school[0] = 50