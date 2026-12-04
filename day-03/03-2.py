with open("input/3.dat") as f:
    grid = [list(x.strip()) for x in f.readlines()]
h, w = len(grid), len(grid[0])

trees = []
for r in range(h):
    for c in range(w):
        if grid[r][c] == "#":
            trees.append((r, c))


def distsq(a, b):
    return (a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1])


mymap = {}
for a in range(len(trees)):
    for b in range(a + 1, len(trees)):
        d = distsq(trees[a], trees[b])
        mymap[d] = mymap.get(d, [])
        mymap[d].append((trees[a], trees[b]))

tot = 0
for sl, pairs in mymap.items():
    pairl = len(pairs)
    if pairl < 4:
        continue
    thisrun = 0
    outof = 0
    for c1 in pairs:
        a, b = c1
        d0 = b[0] - a[0]
        d1 = b[1] - a[1]

        # case1
        ha1 = (a[0] - d1, a[1] + d0)
        hb1 = (b[0] - d1, b[1] + d0)
        if ha1 in trees and hb1 in trees:
            tot += 1

        # case2
        ha2 = (a[0] + d1, a[1] - d0)
        hb2 = (b[0] + d1, b[1] - d0)
        if ha2 in trees and hb2 in trees:
            tot += 1
print(tot // 4)
