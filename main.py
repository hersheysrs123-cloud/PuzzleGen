
import sys
import pdfmaker
import random
import anagram
import cryptogram

with open("quotes.txt", "r", encoding="utf-8") as f:
    quotes = f.read().splitlines()
with open("words.txt", "r", encoding="utf-8") as f:
    words = f.read().splitlines()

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
        while True:
            try:
                num_a = int(input("Enter number of puzzles: "))
                if num_a < 1:
                    print("puzzles with zero or negative puzzles these days i see")
                else:
                    break
            except ValueError:
                print("AYO BRO I SAID ONLY NUMBERS")
        anagrams = random.sample(words, num_a)
        instructions = "Unshuffle the shuffled words and view the answer key at the last page to check your answers!"
        pdf = pdfmaker.create_pdf("Anagrams", instructions)
        answers_a = []
        puzzles_page = 7
        pdf.add_page()
        for i in range(num_a):
            shuffled, answer = anagram.anagram(anagrams[i])
            pdfmaker.draw_anagram_pdf(shuffled, pdf, (i + 1), puzzles_page)
            if puzzles_page < 1:
                puzzles_page = 7
            puzzles_page -= 1
            answers_a.append(answer)
        pdfmaker.write_answers(pdf, answers_a)
        pdf.output("test.pdf")

    # Cryptogram
    elif choice == 2:
        while True:
            try:
                num_c = int(input("Enter number of puzzles: "))
                if num_c < 1:
                    print("puzzles with zero or negative puzzles these days i see")
                else:
                    break
            except ValueError:
                print("AYO BRO I SAID ONLY NUMBERS")
        crypt_list = random.sample(quotes, num_c)
        instructions = "Try to find out the phrase by deciphering a secret key!"
        pdf = pdfmaker.create_pdf("Cryptograms")
        answers_c = []
        for i in range(num_c):
            crypted, author, answer = cryptogram.cryptogram(crypt_list[i])
            print(f"{crypted} - {author}")
            pdfmaker.draw_cryptogram_pdf(crypted, author, pdf, (i + 1))
            answers_c.append(answer)
        pdfmaker.write_answers(pdf, answers_c)
        pdf.output("test.pdf")

    else:
        print("Hey! Enter 0, 1, or 2!")

    print("PDF Generated!")
