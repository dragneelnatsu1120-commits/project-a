import csv
import random

# Load kanji data from CSV
kanji_list = []
with open('kanji_data.csv', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        kanji_list.append(row)

# Show a random kanji flashcard
flashcard = random.choice(kanji_list)
print("Kanji:", flashcard['Kanji'])
print("Reading:", flashcard['Reading'])
print("Meaning:", flashcard['Meaning'])
