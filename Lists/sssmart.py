print("=====Smart Shopping List=====")

shopping_list = ["Milk", "Bread", "Eggs", "Rice"]

print("Total items: ", len(shopping_list))
print("First item: ", shopping_list[0])
print("Last item: ", shopping_list[-1])

print("\nFirst three items: ", shopping_list[:3])
print("Other items: ", shopping_list[1:])

shopping_list[0] = "Almond Milk"
shopping_list.append("Apple")
shopping_list.append("Coffee")
shopping_list.insert(0, "Chicken")

shopping_list.remove("Eggs")
removed = shopping_list.pop(2)
print("Removed; ", removed)

shopping_list.sort()

new_item = input("\nEnter an item to add: ")
shopping_list.append(new_item)
shopping_list.sort()

print("Final Shopping List: ")
for item in shopping_list:
    print("-", item)