import time
from collections import deque

with open("input/9.dat", "r") as f:
    board = [list(x.strip()) for x in f.readlines()]


def pb():
    for x in board:
        print("".join(x))


#         ^       >       v       <
drc = [[-1, 0], [0, 1], [1, 0], [0, -1]]
pb()

conns = {
    "L": (0, 1),
    "|": (0, 2),
    "J": (0, 3),
    "F": (1, 2),
    "-": (1, 3),
    "7": (2, 3),
}

cands = {}
for r in range(len(board)):
    for c in range(len(board[0])):
        ch = board[r][c]
        if ch == "#":
            continue
        cands[(r, c)] = {ch} if ch in conns else set(conns)


def prune(cands, seeds, log, changed):
    q = deque(seeds)
    while q:
        curr = q.popleft()
        r, c = curr
        opts = cands[curr]
        before = len(opts)
        for cand in list(opts):
            for d, (dr, dc) in enumerate(drc):
                opens = d in conns[cand]
                nbr = cands.get((r + dr, c + dc))
                if nbr is None:
                    ok = not opens
                else:
                    back = (d + 2) % 4
                    ok = any((back in conns[n]) == opens for n in nbr)
                if not ok:
                    opts.discard(cand)
                    log.append((curr, cand))
                    if not opts:
                        return False
                    break
        if len(opts) < before:
            changed.add(curr)
            for dr, dc in drc:
                nb = (r + dr, c + dc)
                if nb in cands:
                    q.append(nb)
    return True


def bad(cands, starts):
    viz = set()
    total = len(cands)
    for start in starts:
        if len(cands[start]) != 1 or start in viz:
            continue
        pos, came, n = start, None, 0
        while True:
            viz.add(pos)
            n += 1
            a, b = conns[next(iter(cands[pos]))]
            d = a if a != came else b
            pos = (pos[0] + drc[d][0], pos[1] + drc[d][1])
            came = (d + 2) % 4
            if pos == start:
                if n < total:
                    return True
                break
            if pos in viz or len(cands[pos]) != 1:
                break
    return False


def undo(cands, log):
    for cell, cand in reversed(log):
        cands[cell].add(cand)


calls = 0


def solve(cands, seeds):
    log = []
    changed = set(seeds)

    if not prune(cands, seeds, log, changed) or bad(cands, changed):
        undo(cands, log)
        return False

    unsolved = [k for k, v in cands.items() if len(v) > 1]
    if not unsolved:
        return True

    k = min(unsolved, key=lambda p: len(cands[p]))
    nxt = [k] + [
        (k[0] + dr, k[1] + dc) for dr, dc in drc if (k[0] + dr, k[1] + dc) in cands
    ]
    for opt in list(cands[k]):
        removed = [o for o in cands[k] if o != opt]
        for o in removed:
            cands[k].discard(o)
        if solve(cands, nxt):
            return True
        cands[k].update(removed)

    undo(cands, log)
    return False


ts = time.perf_counter()
ok = solve(cands, list(cands))
te = time.perf_counter()
assert ok
for (r, c), s in cands.items():
    assert len(s) == 1, s
    board[r][c] = next(iter(s))
print()
pb()
print("t", te - ts)

# add up cost
tot = 0
cost = dict(tuple(x.split(".")) for x in "|.2 -.3 F.5 7.7 L.11 J.13".split(" "))
for ri, row in enumerate(board):
    for ci, cell in enumerate(row):
        base = int(cost.get(cell, 0))
        posf = 1 + ri + 1000 * ci
        tot += base * posf
print(tot)
