import sys
import pdfmaker
import re

# Read word and quote files and save to list
with open("quotes.txt", "r", encoding="utf-8") as f:
    quotes = f.read().splitlines()
with open("words.txt", "r", encoding="utf-8") as f:
    words = f.read().splitlines()

# Quote and Word counts
quote_count = 421
word_count = 300

# Limits
limits = f"""Puzzle Limits:
    1) Anagrams: {word_count}
    2) Cryptograms: {quote_count}
    3) Word Search: {word_count}"""

print(limits)
print()

while True:
    try:
        # Input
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

        # Puzzle Type and Function Dictionary
        puzzle_types = {"A": pdfmaker.draw_anagram_pdf, "B": pdfmaker.draw_cryptogram_pdf, "C": pdfmaker.draw_wordsearch_pdf}

        # Quit
        if types == "0":
            print("\nThanks for using the Puzzle Generator!")
            sys.exit()

        # Single number input check
        if 0 in num_o:
            print("Enter a number only if you want that puzzle type, don't enter 0!\n")
            continue

        # PDF Creation and Output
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

        # Number AND Letter check
        else:
            print("Enter a letter AND a number!")

    # Excepts
    except KeyError:
        print("Please enter only letters that are allowed!")
    except IndexError:
        print("Please don't enter a letter if you don't need any puzzles from it!")
    except ValueError:
        print(f"You have exceeded the maximum count for one of the puzzle types. Please read the limits!")
        print(limits)

    print()