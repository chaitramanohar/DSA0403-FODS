import string

text = """Python is easy. Python is powerful.
Python is useful for data analysis."""

text = text.lower()

for p in string.punctuation:
    text = text.replace(p, "")

words = text.split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("Word Frequency Distribution:")

for word, count in frequency.items():
    print(word, ":", count)
