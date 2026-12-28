from fpdf import FPDF
import textwrap
import random
import string
import copy
import anagram
import cryptogram
import wordsearch as ws


with open("quotes.txt", "r", encoding="utf-8") as f:
    quotes = f.read().splitlines()
with open("words.txt", "r", encoding="utf-8") as f:
    words = f.read().splitlines()

answers = {}

def create_pdf():
    pdf = FPDF(unit="in", format="Letter")
    pdf.set_margins(0.75, 0.75, 0.75)
    pdf.set_auto_page_break(True, margin=0.75)
    pdf.set_font("Courier", size=16)
    return pdf

def draw_cryptogram_pdf(num, pdf, part):
    crypt_list = random.sample(quotes, num)
    instructions = "Try to find out the phrase by deciphering a secret key!"
    puzzle_type = "Cryptograms"
    pdf.set_font_size(42)
    pdf.multi_cell(w=0, h=0.3, text=puzzle_type, new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font_size(16)
    pdf.ln(0.2) 
    pdf.multi_cell(w=0, h=0.3, text=instructions, new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(0.5)
    answers_c = []

    for i in range(num):
        crypted, author, answer = cryptogram.cryptogram(crypt_list[i])
        answers_c.append(answer)
        lines = textwrap.wrap(crypted, width=24)

        space_left = pdf.h - 0.75 - pdf.get_y()
        needed = 1.4 + len(lines) * 0.7
        if space_left < needed:
            pdf.add_page()
        elif i != 0:
            pdf.ln(0.5)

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

    answers[f"{part} - Cryptogram"] = answers_c
    return pdf, answers


def draw_anagram_pdf(num, pdf, part):
    instructions = "Unshuffle each word and view the answer key at the last page to check your answers!"
    puzzle_type = "Anagrams"
    pdf.set_font_size(42)
    pdf.multi_cell(w=0, h=0.3, text=puzzle_type, new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font_size(16)
    pdf.ln(0.2) 
    pdf.multi_cell(w=0, h=0.3, text=instructions, new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(0.5)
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

        answers_a.append(answer)

    answers[f"{part} - Anagram"] = answers_a
    return pdf, answers

def draw_wordsearch_pdf(num, pdf, part):
    answers_ws = []
    finalgrid = []
    alphabets = string.ascii_uppercase
    grid_size = 16
    number = 12
    instructions = "Find the hidden words! (Up, Down, Left, Right - Any Direction BUT Diagonal)"
    puzzle_type = "Word Search"
    pdf.set_font_size(42)
    pdf.multi_cell(w=0, h=0.3, text=puzzle_type, new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font_size(16)
    pdf.ln(0.2) 
    pdf.multi_cell(w=0, h=0.3, text=instructions, new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(0.5)
    pdf.add_page()
    for i in range(num):
        pdf.set_font_size(28)
        pdf.multi_cell(w=0, h=0.3, text=f"Puzzle {i + 1}", new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.set_font_size(22)
        pdf.ln(0.2)
        wordlist = random.sample(ws.totalwordlist, number)
        finalgrid = ws.make_grid(grid_size)
        placed = ws.place_word(finalgrid, wordlist)
        answers_ws_one = copy.deepcopy(finalgrid)
        answers_ws.append(answers_ws_one)
        for r in range(grid_size):
            for c in range(grid_size):
                if finalgrid[r][c] == ".":
                    finalgrid[r][c] = random.choice(alphabets)
        box = 0.4
        start = (pdf.w - grid_size * box) / 2
        for row in finalgrid:
            pdf.set_x(start)
            for c in row:
                pdf.cell(box, box, c, align="C")
            pdf.ln(box)
        pdf.ln(0.5)

        w_start = (pdf.w - (2 * start)) / 3
        pdf.set_x(start)
        for w in placed:
            pdf.cell(w_start, box, w, align="C")
            if (placed.index(w) + 1) % 3 == 0:
                pdf.ln(0.5)
                pdf.set_x(start)
        if i != num - 1:
            pdf.add_page()
    answers[f"{part} - Word Search"] = answers_ws
    return pdf, answers

def write_answers(pdf, answers):
    pdf.add_page()
    pdf.set_font_size(42)
    pdf.multi_cell(w=0, h=0.3, text="Answers", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(0.5)

    for puzzle, key in answers.items():
        pdf.set_font_size(28)
        pdf.multi_cell(w=0, h=0.3, text=f"{puzzle} Answers", new_x="LMARGIN", new_y="NEXT", align="L")
        pdf.set_font_size(22)
        pdf.ln(0.25)
        if "Word Search" in puzzle:
            for i in range(len(key)):
                box = 0.4
                start = (pdf.w - ws.grid_size * box) / 2
                pdf.set_font_size(28)
                pdf.multi_cell(w=0, h=0.3, text=f"Puzzle {i + 1}", new_x="LMARGIN", new_y="NEXT", align="C")
                pdf.ln(0.5)
                pdf.set_font_size(22)
                for row in key[i]:
                    pdf.set_x(start)
                    for c in row:
                        pdf.cell(box, box, c, align="C")
                    pdf.ln(box)
                pdf.add_page()
        else:
            for i in range(len(key)):
                with pdf.unbreakable() as doc:
                    doc.multi_cell(w=0, h=0.3, text=f"{i + 1}: {key[i]}", new_x="LMARGIN", new_y="NEXT", align="L")
                pdf.ln(0.2)
            pdf.add_page()

    pdf.ln(0.5)
    pdf.multi_cell(w=0, h=0.3, text="----- Made by Harshith RS -----", new_x="LMARGIN", new_y="NEXT", align="C")