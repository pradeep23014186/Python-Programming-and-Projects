# Analyse a sentence entered by the user
import re
from collections import Counter

text = input("Enter a paragraph: ")
words = re.findall(r"\b[\w']+\b", text.lower())
print("Characters:", len(text))
print("Words:", len(words))
print("Unique words:", len(set(words)))
print("Most common words:", Counter(words).most_common(5))
