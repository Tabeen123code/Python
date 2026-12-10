word = input("Enter a word: ").lower()
vowel = 0

for letter in word:
    if letter in "aeiou":
        vowel += 1

print(f"Vowel count {vowel}")