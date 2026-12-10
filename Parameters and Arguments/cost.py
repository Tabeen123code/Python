def travel_cost(distance, fuel_cost, fuel_used):

    cost = distance / fuel_used * fuel_cost

    return cost

distance = float(input("Enter the distance traveled (in km): "))
fuel_cost = float(input("Enter the cost of fuel per liter: "))
fuel_used = float(input("Enter the fuel used (in liters): "))

cost = travel_cost(distance, fuel_cost, fuel_used)
print("Estimated travel cost: ", cost)