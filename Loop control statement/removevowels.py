text = "Hello World"
vowels = "aeiouAEIOU"

print("String without vowels")
for char in text:
    for char in vowels:
        continue
    print(char, end="")