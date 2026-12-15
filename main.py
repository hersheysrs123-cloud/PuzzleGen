
import sys
import anagram
import cryptogram

with open("quotes.txt", "r", encoding="utf-8") as f:
    quotes = f.read().splitlines()

while True:
    try:
        choice = int(input("""Enter type of puzzle:
            1) Anagram
            2) Cryptogram
            0) Quit
        Type: """))
    except ValueError:
        print("ayo bro! i said 0, 1, or 2, no alphabets or funny lookin characters!")
        continue

    # Quit
    if choice == 0:
        sys.exit()

    # Anagram
    elif choice == 1:
        print(anagram.anagram("hailo"))

    # Cryptogram
    elif choice == 2:
        crypted, author = cryptogram.cryptogram(quotes)
        print(f"{crypted} — {author}")

    else:
        print("Hey! Enter 0, 1, or 2!")
