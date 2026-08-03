# Convert all strings in a list to uppercase
words = ["hello", "world", "python"]
uppercase_words = list(map(str.upper, words))
print(uppercase_words)

def to_upper(name):
    return name.upper()

words = ["Kuldeep", "Bhushan", "Jaydeep"]
uppercase_words = list(map(to_upper, words))
print(uppercase_words)

#using lambda function
words = ["Pramod", "Sagar", "Varsha"]
uppercase_words = list(map(lambda name: name.upper(), words))
print(uppercase_words)