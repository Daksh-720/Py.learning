import random
import string


chars = " " + string.digits + string.punctuation + string.ascii_letters
chars = list(chars)
random.shuffle(chars)
key = chars.copy()
random.shuffle(key)

# print("chars: ", chars)
# print("key: ", key)


text = input("Enter text to Encrypt: ")
morphed_text = ""

for letter in text:
    index = chars.index(letter)
    morphed_text += key[index]

print("Og_text: ", text)
print("Morphed_text: ", morphed_text)

print("\n\n")

#decryption
d_text = input("Enter morphed text to Decrypt: ")
norm = ""

for letter in d_text:
    index = key.index(letter)
    norm += chars[index]

print("Morphed_text: ", d_text)
print("Og_text: ", norm)