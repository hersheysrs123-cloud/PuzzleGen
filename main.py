
import sys
import pdfmaker
import random
import re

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

puzzle_types = {"A": pdfmaker.draw_anagram_pdf, "B": pdfmaker.draw_cryptogram_pdf}

# Quit
if types == "0":
    sys.exit()

elif order and num_o:
    pdf = pdfmaker.create_pdf()
    for i in range(len(order)):
        pdf.add_page()
        pdfout, answers = puzzle_types[order[i]](num_o[i], pdf, i + 1)
    pdfmaker.write_answers(pdf, answers)
    pdfout.output("test.pdf")
    print(f"PDF Generated!")

else:
    print("Enter a letter AND a number you idiot")