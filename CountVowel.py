vowels = {'a', 'e', 'i', 'o', 'u'}
word = "Programming"
count = 0

for character in word:
    if character.lower() in vowels:
        count += 1

print(count)  # Output: 3