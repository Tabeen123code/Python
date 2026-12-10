target = 7
print(f"Printing numbers until reaching target{target}: ")

for num in range(1, 11):
    if num == target:
        break
    print(num, end=" ")