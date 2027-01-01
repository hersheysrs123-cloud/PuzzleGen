import random
import string

# Initialisation and Declarations
finalgrid = []
totalwordlist = []
alphabets = string.ascii_uppercase
grid_size = 16
num = 12

# Open word list and shorlist words
with open("words.txt", "r", encoding="utf-8") as f:
    words = f.read().splitlines()
for i in words:
    if len(i) <= grid_size - 3:
        totalwordlist.append(i)

def print_grid(grid):
    """Grid Printing Function"""
    for row in range(len(grid)):
        print(" ".join(grid[row]))

def make_grid(size):
    """Grid Creation Function"""
    grid = []
    for r in range(size):
        row = []
        for c in range(size):
            row.append(".")
        grid.append(row)
    return grid

def place_word(grid, words):
    """Word Placement Funtion. Picks random direction and plaes words accordingly."""
    placed = []
    length = len(grid)
    for word in words:
        placable_count = 0
        dir = random.randint(0, 3)
        # 0 = w, 1 = a, 2 = s, 3 = d
        # w means normal, facing down - s is reverse
        # d means normal, left to right - a is reverse
        allowed = length - len(word)
        if dir == 0 or dir == 2:
            if dir == 2: word = word[::-1]
            while placable_count < 99:
                placable_count += 1
                row = random.randint(0, allowed)
                col = random.randint(0, length - 1)
                placable = can_place(grid, word, row, col, dir)
                if placable:
                    break
            if placable:
                for i in range(len(word)):
                    grid[row + i][col] = word[i]
                if dir == 2: word = word[::-1]
                placed.append(word)
        elif dir == 1 or dir == 3:
            if dir == 1: word = word[::-1]
            while placable_count < 99:
                placable_count += 1
                row = random.randint(0, length - 1)
                col = random.randint(0, allowed)
                placable = can_place(grid, word, row, col, dir)
                if placable:
                    break
            if placable:
                for i in range(len(word)):
                    grid[row][col + i] = word[i]
                if dir == 1: word = word[::-1]
                placed.append(word)
    return placed

def can_place(grid, word, row, col, dir):
    """Checks if a word can be placed in a spot"""
    if dir == 0 or dir == 2:
        for i in range(len(word)):
            if grid[row + i][col] != word[i] and grid[row + i][col] != ".":
                return False
    elif dir == 1 or dir == 3:
        for i in range(len(word)):
            if grid[row][col + i] != word[i] and grid[row][col + i] != ".":
                return False
    return True

# Debugging and Testing effectiveness of the program
for i in range(1):
    wordlist = random.sample(totalwordlist, num)
    finalgrid = make_grid(grid_size)
    placed = place_word(finalgrid, wordlist)
    for r in range(grid_size):
        for c in range(grid_size):
            if finalgrid[r][c] == ".":
                finalgrid[r][c] = random.choice(alphabets)
    #print_grid(finalgrid)
    #print()
    #print(placed)