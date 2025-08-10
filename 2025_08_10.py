import string

print("")

sentence = input("Enter a sentence: ".lower())
sentenceletters = set(sentence)

letters = set(string.ascii_lowercase)

print("")

if letters.issubset(sentenceletters):
    print("It's a pangram!")
else:
    print("It's NOT a pangram.")
