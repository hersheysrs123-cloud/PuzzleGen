
import sys
import anagram
import cryptogram

choice = int(input("""Enter type of puzzle:
    1) Anagram
    2) Cryptogram
    0) Quit
Type: """))

# Quit
if choice == 0:
    sys.exit()

# Anagram
if choice == 1:
    print(anagram.anagram("hailo"))

# Cryptogram
if choice == 2:
    print(cryptogram.cryptogram("Fear is the mind-killer, always."))