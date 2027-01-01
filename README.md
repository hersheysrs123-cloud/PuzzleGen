# Puzzle Generator
### This is a terminal based Puzzle Generator that outputs solvable puzzles in PDF form.
### Features:
- 3 different puzzle types
    - Anagram
    - Cryptogram
    - Word Search
- Multiple puzzle types in one document (repeatable)
- Ordered answer key at the end of the file
---
## How to use it
Download the repository, then install fpdf2.

Python is REQUIRED
### Required commands:
```bash
git clone https://github.com/hersheysrs123-cloud/PuzzleGen/
cd PuzzleGen
pip install fpdf2
python main.py
```

After running the above commands, you will be asked for the puzzle type with input instructions. Follow the input instructions, and after the PDF is created it will be outputted as "test.pdf".

The output will always be "test.pdf", and will be rewritten to the same file, so rename or make a copy of the file after it is generated.

---
## Credits and AI Declaration
### Credits
- [La Rochefoucauld's Maxims](https://www.gutenberg.org/ebooks/9105)

### AI Declaration
AI *was* used in the making of this project. AI was used solely as a guide, for explanations, testing and helped debugging when there were difficult bugs.

All code was written by me.

The Amazing Claude was used to generate 300 words for the word list.
