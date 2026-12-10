# Create the same pattern using string multiplication
rows = 5

# Repeat the loop for each row, from 1 to 5
for row in range(1, rows + 1):
    # Print "*" repeated "row" times
    # Each new row contains one more "*" than the previous row
    print("*" * row)