fuel = 500
ice_cream = 120
cargo_weight = 850

remaining_fuel = fuel - 150

ice_cream_per_astronaut = ice_cream / 4


safe_to_launch = cargo_weight < 1000

print("Remaining fuel:", remaining_fuel, "liters")
print("Ice cream per astronaut:", ice_cream_per_astronaut, "packets")
print("Safe to launch:", safe_to_launch)