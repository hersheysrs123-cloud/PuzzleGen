import random
import sys

choice = int(input("""Enter type of puzzle:
    1) Anagram
    0) Quit
Type: """))

# Quit
if choice == 0:
    sys.exit()

# Anagram
if choice == 1:
    anagram = "baba"
    anagram = anagram.upper()
    phrase = []
    for part in anagram.split():
        word = []
        if part.isalpha():
            for ch in part:
                word.append(ch)
            og_word = list(word)
            while True:
                random.shuffle(word)
                matches = [x == y for x, y in zip(og_word, word)]
                if not any(matches):
                    break
            final = "".join(word)
            phrase.append(final)
    print(" ".join(phrase))