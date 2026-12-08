#Count Consonants in a string

vowels = {'a', 'e', 'i', 'o', 'u'}
word = "Programming"
vowelscount = 0
vowelscount = 0
consonantscount = 0
for character in word:
    if character.lower() in vowels:
        vowelscount +=1
    else:
        consonantscount +=1
        
print(vowelscount)
print(consonantscount)
    