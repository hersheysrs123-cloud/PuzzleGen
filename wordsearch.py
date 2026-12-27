import random


finalgrid = []

def print_grid(grid):
    for row in range(len(grid)):
        print(" ".join(grid[row]))

def make_grid(size):
    grid = []
    for r in range(size):
        row = []
        for c in range(size):
            row.append(".")
        grid.append(row)
    return grid

def place_word(grid, words):
    length = len(grid)
    for word in words:
        dir = random.randint(0, 3)
        # 0 = w, 1 = a, 2 = s, 3 = d
        # w means normal, facing down - s is reverse
        # d means normal, left to right - a is reverse
        allowed = length - len(word)
        if dir == 0 or dir == 2:
            if dir == 2: word = word[::-1]
            while True:
                row = random.randint(0, allowed)
                col = random.randint(0, length - 1)
                placable = can_place(grid, word, row, col, dir)
                if placable:
                    break
            for i in range(len(word)):
                grid[row + i][col] = word[i]
        elif dir == 1 or dir == 3:
            if dir == 1: word = word[::-1]
            while True:
                row = random.randint(0, length - 1)
                col = random.randint(0, allowed)
                placable = can_place(grid, word, row, col, dir)
                if placable:
                    break
            for i in range(len(word)):
                grid[row][col + i] = word[i]

def can_place(grid, word, row, col, dir):
    if dir == 0 or dir == 2:
        for i in range(len(word)):
            if grid[row + i][col] != word[i] and grid[row + i][col] != ".":
                return False
    elif dir == 1 or dir == 3:
        for i in range(len(word)):
            if grid[row][col + i] != word[i] and grid[row][col + i] != ".":
                return False
    return True

for i in range(100):
    wordlist = ["CAT", "TOP", "MAT"]
    finalgrid = make_grid(7)
    place_word(finalgrid, wordlist)
    print_grid(finalgrid)
    print()