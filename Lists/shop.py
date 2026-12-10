shopping_list = []

shopping_list.append("Milk")
shopping_list.append("Bread")
shopping_list.append("Eggs")
shopping_list.insert(0, "Coffee")

print("Shopping List: ", shopping_list)
print("Total items: ", len(shopping_list))

shopping_list.remove("Eggs")
shopping_list.sort()

print("Final List: ", shopping_list)
print("Total items: ", len(shopping_list))