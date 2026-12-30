
import string
import matplotlib.pyplot as plt
from collections import Counter
import nltk
from nltk.corpus import stopwords

# Download stopwords
nltk.download('stopwords')

# Customer feedback data
feedback = [
    "The product is very good",
    "Good product and excellent quality",
    "The quality is good",
    "Excellent product and good service",
    "The service is very good"
]

# Get stopwords
stop_words = set(stopwords.words('english'))

# Preprocessing
words = []

for text in feedback:
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))

    for word in text.split():
        if word not in stop_words:
            words.append(word)

# Calculate frequency
frequency = Counter(words)

# Get user input
N = int(input("Enter top N words: "))

# Display top N words
top_words = frequency.most_common(N)

print("\nTop Frequent Words:")
for word, count in top_words:
    print(word, ":", count)

# Plot bar graph
word_list = [x[0] for x in top_words]
count_list = [x[1] for x in top_words]

plt.bar(word_list, count_list)
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.title("Word Frequency Analysis")
plt.xticks(rotation=45)
plt.show()

