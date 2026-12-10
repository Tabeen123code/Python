# Outer loop for the trays (Runs 3 times)
for tray_number in range(1, 4):
  print(f"--- Starting Tray {tray_number} ---")

  # Inner loop for the cupcakes (Runs 5 times per tray)
  for cupcake_number in range(1, 6):
    print(f"Cupcake {cupcake_number}: Add blue frosting and 1 star-sprinkle")

  print(f"Slide Tray {tray_number} into the display window!\n")