from collections import Counter

with open("notes.txt", encoding="utf-8") as file:
    words = file.read().lower().split()

for word, count in Counter(words).most_common(10):
    print(word, count)