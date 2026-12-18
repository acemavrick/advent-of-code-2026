with open("input/9.dat", "r") as f:
    board = [list(x.strip()) for x in f.readlines()]


def pb():
    for x in board:
        print("".join(x))


drc = [[-1, 0], [0, 1], [1, 0], [0, -1]]
oks = ["|F7", "-7J", "|LJ", "-LF"]
changed = True
while changed:
    changed = False
    for ri in range(len(board)):
        for ci in range(len(board[0])):
            val = board[ri][ci]
            if val != ".":
                continue
            mp = []
            for i, (dr, dc) in enumerate(drc):
                nr, nc = ri + dr, ci + dc
                if nr < 0 or nr >= len(board) or nc < 0 or nc >= len(board[0]):
                    mp.append(0)
                    continue
                tv = board[nr][nc]
                if tv == ".":
                    mp.append(-1)
                elif tv in oks[i]:
                    mp.append(1)
                else:
                    mp.append(0)
            if mp.count(1) == 2:
                mp = [int(x == 1) for x in mp]
            elif mp.count(0) == 2:
                mp = [int(x != 0) for x in mp]
            else:
                continue
            curr = ""
            match mp:
                case [1, 1, 0, 0]:
                    curr = "L"
                case [1, 0, 1, 0]:
                    curr = "|"
                case [1, 0, 0, 1]:
                    curr = "J"
                case [0, 1, 1, 0]:
                    curr = "F"
                case [0, 1, 0, 1]:
                    curr = "-"
                case [0, 0, 1, 1]:
                    curr = "7"
            board[ri][ci] = curr
            changed = True
pb()
tot = 0
cost = dict(tuple(x.split(".")) for x in "|.2 -.3 F.5 7.7 L.11 J.13".split(" "))
for ri, row in enumerate(board):
    for ci, cell in enumerate(row):
        base = int(cost.get(cell, 0))
        posf = 1 + ri + 1000*ci
        tot += base * posf
print(tot)
