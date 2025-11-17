data = ['v', 'p', 'k', 'u', 'e', 'l', 'n', 'c', 'f', 'a', 's', 'r', 'd', 'i', 'y', 'h']
join = " ". join(data).upper()
wordlength = 4
word = ""
for i in range(wordlength):
    letterIndex = 4 * i + 1
    word += data[letterIndex].upper()
print("base data : ", join)
print(f"hidden word : {word}")