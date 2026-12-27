grid = []
def make_grid(size):
    for r in range(size):
        row = []
        for c in range(size):
            row.append(".")
        rowstring = " ".join(row)
        grid.append(rowstring)
        print(rowstring)

make_grid(5)