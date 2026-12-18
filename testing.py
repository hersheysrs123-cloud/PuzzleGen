
import sys
import pdfmaker
import random
import re
import anagram
import cryptogram

with open("quotes.txt", "r", encoding="utf-8") as f:
    quotes = f.read().splitlines()
with open("words.txt", "r", encoding="utf-8") as f:
    words = f.read().splitlines()

types = input("""Enter Puzzle Types and Count:
A) Anagrams
B) Cryptograms
0) Exit
Example: A4B10
Types: """)
types = types.upper()
result = re.findall(r"[a-zA-Z]+|\d+", types)
print(result)
order = [i for i in result if i.isalpha()]
num_o = [int(j) for j in result if not j.isalpha()]
print(order)

puzzles_page = 7
puzzle_types = {"A": pdfmaker.draw_anagram_pdf, "B": pdfmaker.draw_cryptogram_pdf}

# Quit
if types == "0":
    sys.exit()

for i in range(len(order)):
    pdfout = puzzle_types[order[i]](num_o[i])
    pdfout.output("test.pdf")

print(f"PDF Generated!")