from fpdf import FPDF
import textwrap
import random
import anagram
import cryptogram


with open("quotes.txt", "r", encoding="utf-8") as f:
    quotes = f.read().splitlines()
with open("words.txt", "r", encoding="utf-8") as f:
    words = f.read().splitlines()


def create_pdf(puzzle_type, instructions):
    pdf = FPDF(unit="in", format="Letter")
    pdf.set_margins(0.75, 0.75, 0.75)
    pdf.set_auto_page_break(True, margin=0.75)
    pdf.set_font("Courier", size=16)
    pdf.add_page()
    pdf.set_font_size(42)
    pdf.multi_cell(w=0, h=0.3, text=puzzle_type, new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font_size(16)
    pdf.ln(0.5) 
    pdf.multi_cell(w=0, h=0.3, text=instructions, new_x="LMARGIN", new_y="NEXT", align="C")
    return pdf

def draw_cryptogram_pdf(num):
    crypt_list = random.sample(quotes, num)
    instructions = "Try to find out the phrase by deciphering a secret key!"
    puzzle_type = "Cryptograms"
    pdf = create_pdf(puzzle_type, instructions)
    answers_c = []

    for i in range(num):
        pdf.add_page()
        crypted, author, answer = cryptogram.cryptogram(crypt_list[i])
        answers_c.append(answer)
        lines = textwrap.wrap(crypted, width=24)
        pdf.set_font_size(22)
        pdf.multi_cell(w=0, h=0.3, text=f"Puzzle {i + 1}", new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.set_font_size(16)
        pdf.ln(0.2)
        for line in lines:
            top = ""
            bottom = ""
            for ch in line:
                top += ch + " "
                if ch.isalpha():
                    bottom += "_ "
                elif ch.isspace():
                    bottom += "  "
                else:
                    bottom += ch + " "
            pdf.multi_cell(w=0, h=0.3, text=top, new_x="LMARGIN", new_y="NEXT", align="L")
            pdf.multi_cell(w=0, h=0.3, text=bottom, new_x="LMARGIN", new_y="NEXT", align="L")
            pdf.ln(0.1)
        pdf.ln(0.1)
        pdf.multi_cell(w=0, h=0.3, text=f"- {author}", new_x="LMARGIN", new_y="NEXT", align="L")

    write_answers(pdf, answers_c)

    return pdf

    crypt_list = random.sample(quotes, num_c)
    instructions = "Try to find out the phrase by deciphering a secret key!"
    puzzle_type = "Cryptograms"
    pdf = pdfmaker.create_pdf(puzzle_type, instructions)
    answers_c = []
    for i in range(num_c):
        crypted, author, answer = cryptogram.cryptogram(crypt_list[i])
        pdfmaker.draw_cryptogram_pdf(crypted, author, pdf, (i + 1))
        answers_c.append(answer)
    pdfmaker.write_answers(pdf, answers_c)
    pdf.output("test.pdf")

def draw_anagram_pdf(num):
    puzzles_page = 7
    instructions = "Unshuffle the shuffled words and view the answer key at the last page to check your answers!"
    puzzle_type = "Anagrams"
    pdf = create_pdf(puzzle_type, instructions)
    pdf.add_page()
    anagrams = random.sample(words, num)
    answers_a = []

    for i in range(num):
        shuffled, answer = anagram.anagram(anagrams[i])
        lines = textwrap.wrap(shuffled, width=24)
        pdf.set_font_size(22)
        pdf.multi_cell(w=0, h=0.3, text=f"Puzzle {i + 1}", new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.set_font_size(16)
        pdf.ln(0.2)
        for line in lines:
            top = ""
            bottom = ""
            for ch in line:
                top += ch + " "
                bottom += "_ "
            pdf.multi_cell(w=0, h=0.3, text=top, new_x="LMARGIN", new_y="NEXT", align="L")
            pdf.multi_cell(w=0, h=0.3, text=bottom, new_x="LMARGIN", new_y="NEXT", align="L")
            pdf.ln(0.1)
        pdf.ln(0.1)

        puzzles_page -= 1
        if puzzles_page < 1:
            puzzles_page = 7
            pdf.add_page()
        answers_a.append(answer)

    write_answers(pdf, answers_a)
    return pdf

def write_answers(pdf, answers):
    pdf.add_page()
    pdf.set_font_size(28)
    pdf.multi_cell(w=0, h=0.3, text="Answers", new_x="LMARGIN", new_y="NEXT", align="L")
    pdf.set_font_size(16)
    pdf.ln(0.2)
    for i in range(len(answers)):
        pdf.multi_cell(w=0, h=0.3, text=f"{i + 1}: {answers[i]}", new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.ln(0.2)
    pdf.ln(0.5)
    pdf.multi_cell(w=0, h=0.3, text="----- Made by Harshith RS -----", new_x="LMARGIN", new_y="NEXT", align="C")