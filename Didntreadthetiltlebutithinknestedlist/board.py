board = [
    ["House", "Tree", "Rock", "Water"], 
    ["Tree", "House", "Rock", "Tree"], 
    ["Water", "Rock", "Treasure", "House"], 
    ["Tree", "Water", "Rock", "House"]
]

print("First row: ", board[0])
print("First row nseconf item: ", board[0][1])
print("Last item: ", board[-1][-1])

board[1][2] = "Treasure"
board[3][0] = "Castle"

print("\n===Board Game===")

for row in board:
    for item in row:
        print(item, end=" | ")
    print()


tree_count = 0

for row in board:
    for item in row:
        if item == "Tree":
            tree_count += 1

print('\nTotal Trees', tree_count)