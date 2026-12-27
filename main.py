
import sys
import pdfmaker
import random
import re

with open("quotes.txt", "r", encoding="utf-8") as f:
    quotes = f.read().splitlines()
with open("words.txt", "r", encoding="utf-8") as f:
    words = f.read().splitlines()

quote_count = 421
word_count = 50

limits = f"""Puzzle Limits:
    1) Anagrams: {word_count}
    2) Cryptograms: {quote_count}"""

print(limits)
print()

while True:
    try:
        types = input("""Enter Puzzle Types and Count:
        A) Anagrams
        B) Cryptograms
        C) Word Search
        0) Exit
        Example: A4B10
        Types: """)
        types = types.upper()
        result = re.findall(r"[a-zA-Z]+|\d+", types)
        # print(result)
        order = [i for i in result if i.isalpha()]
        num_o = [int(j) for j in result if not j.isalpha()]
        # print(order)

        puzzle_types = {"A": pdfmaker.draw_anagram_pdf, "B": pdfmaker.draw_cryptogram_pdf, "C": pdfmaker.draw_wordsearch_pdf}

        # Quit
        if types == "0":
            print("\nThanks for using the Puzzle Generator!")
            sys.exit()

        if 0 in num_o:
            print("Enter a number only if you want that puzzle type, don't enter 0!\n")
            continue

        elif order and num_o:
            pdf = pdfmaker.create_pdf()
            for i in range(len(order)):
                pdf.add_page()
                pdfout, answers = puzzle_types[order[i]](num_o[i], pdf, i + 1)
            pdfmaker.write_answers(pdf, answers)
            pdfout.output("test.pdf")
            print(f"PDF Generated!")
            print("Thanks for using the Puzzle Generator!")
            break
            
        else:
            print("Enter a letter AND a number you idiot")
    
    except KeyError:
        print("Please enter only letters that are allowed!")
    except ValueError:
        print(f"You have exceeded the maximum count for one of the puzzle types. Please read the limits!")
        print(limits)

    print()