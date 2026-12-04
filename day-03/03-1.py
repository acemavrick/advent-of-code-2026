with open("input/3.dat") as f:
    grid = [list(x.strip()) for x in f.readlines()]
h, w = len(grid), len(grid[0])

tot = 0
for r in range(h):
    for c in range(w):
        if grid[r][c] == ".":
            continue
        for s in range(1, min(h - r, w - c)):
            if grid[r + s][c] == grid[r][c + s] == grid[r + s][c + s] == "#":
                tot += 1
print(tot)
