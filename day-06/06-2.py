from collections import deque

with open("input/6.dat") as f:
    lines = map(str.strip, f.readlines())

def print_grid(grid,  var):
    for row in grid:
        if not var:
            print(row)
        else:
            print("".join([str(x) if x in (1, 2, 3) else "." for x in row ]))
            

def print_graph(coords, sl, simple):
    gd = [[0] * sl for _ in range(sl)]
    for x in coords.keys():
        if simple:
            gd[coords[x][0]][coords[x][1]] = 1
        else:
            gd[coords[x][0]][coords[x][1]] = x
    for row in gd:
        print(row)


sGCoords = {1: (11, 20), 2: (10, 22), 3: (12, 20)}  # expected: 7: 12,22
tGCoords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

givenCoords = tGCoords  # switch for sample and true

graph = {}
for l in lines:
    a, bs = l.split("-")
    a = int(a)
    bs = set(map(int, bs.split(",")))
    graph[a] = graph.get(a, set())
    for x in bs:
        graph[x] = graph.get(x, set())
        graph[a].add(x)
        graph[x].add(a)

corners = set()
edges = set()
interiors = set()
guinea = set()

for k in graph.keys():
    guinea.add(k)
    match len(graph[k]):
        case 2:
            corners.add(k)
        case 3:
            edges.add(k)
        case _:
            interiors.add(k)

sl = int(len(guinea) ** 0.5)

dists = {}
for x in corners:
    dists[x] = 0
for x in edges:
    dists[x] = 1

for c in corners:
    # bfs
    visited = set()
    q = deque([c])
    while q:
        curr = q.popleft()
        if curr in visited:
            continue
        visited.add(curr)

        for x in graph[curr]:
            q.append(x)
            if x in dists:
                dists[x] = min(dists[curr] + 1, dists[x])
            else:
                dists[x] = dists[curr] + 1

layers = {}
for x in dists.keys():
    d = dists[x]
    layers[d] = layers.get(d, set())
    layers[d].add(x)

# print(layers)

lc = list(corners)
coords = {lc[0]: (0, 0)}
for x, y in zip(graph[lc[0]], ((0, 1), (1, 0))):
    # there should be two
    coords[x] = y

# print("seed", coords)

a, b = graph[lc[0]]
diagonalCorners = set()


def magic(x):
    next = x
    while True:
        old = next
        nextP = list(set(graph[next]) - coords.keys() - layers[2])
        assert len(nextP) == 1, f"(1) axis next is len 1 {nextP}"
        next = nextP[0]
        nC = tuple(min(x + 1, (x + 1) * x) for x in coords[old])
        coords[next] = nC
        if next in corners:
            diagonalCorners.add(next)
            break


magic(a)
magic(b)

# print_graph(coords, sl, True)
leftover = list(corners - diagonalCorners - set([lc[0]]))
assert len(leftover) == 1, f"{leftover}"
leftover = leftover[0]
# print(leftover)
coords[leftover] = (sl - 1, sl - 1)
# fill edges
tr, bl = list(sorted(diagonalCorners, key=lambda a: coords[a]))
# print((tr, coords[tr]), (bl, coords[bl]))

next = tr
while True:
    old = next
    nextP = list(set(graph[next]) - coords.keys() - layers[2])
    if not nextP:
        break
    assert len(nextP) == 1, f"tr axis next is len 1 {nextP}"
    next = nextP[0]
    nC = (coords[old][0] + 1, coords[old][1])
    coords[next] = nC


next = bl
while True:
    old = next
    nextP = list(set(graph[next]) - coords.keys() - layers[2])
    if not nextP:
        break
    assert len(nextP) == 1, f"bl axis next is len 1 {nextP}"
    next = nextP[0]
    nC = (coords[old][0], coords[old][1] + 1)
    coords[next] = nC

# print_graph(coords, sl, True)

trugrid = [[0] * sl for _ in range(sl)]
for x in coords.keys():
    trugrid[coords[x][0]][coords[x][1]] = x
# print("solving")
# print(corners)
# print_graph(coords, sl, False)
for r in range(1, sl - 1):
    for c in range(1, sl - 1):
        # print_graph(coords, sl, False)
        ll, tt = trugrid[r][c - 1], trugrid[r - 1][c]
        curr = graph[ll] & graph[tt] - corners - set([trugrid[r - 1][c - 1]])
        # print(r, c, curr, ll, tt, graph[ll], graph[tt])
        assert len(curr) == 1
        pt = curr.pop()
        coords[pt] = (r, c)
        trugrid[r][c] = pt


def reflect_cols():
    for r in range(sl):
        for c in range(sl // 2):
            trugrid[r][c], trugrid[r][sl - c - 1] = (
                trugrid[r][sl - c - 1],
                trugrid[r][c],
            )
    return reassign_coords()


def reflect_rows():
    for r in range(sl // 2):
        for c in range(sl):
            trugrid[r][c], trugrid[sl - r - 1][c] = (
                trugrid[sl - r - 1][c],
                trugrid[r][c],
            )
    return reassign_coords()

def reassign_coords():
    ncoords = {}
    for r in range(sl):
        for c in range(sl):
            ncoords[trugrid[r][c]] = (r,c)
    return ncoords

def rotate_cw():
    global trugrid
    trugrid = [list(row) for row in zip(*trugrid[::-1])]
    return reassign_coords()

# print_grid(trugrid, True) 
# print("finding")
coords = rotate_cw()
coords = rotate_cw()
coords = rotate_cw()
# print_grid(trugrid, True) 

def calc_deltas():
    ds = {}
    for x in givenCoords.keys():
        cgc, cgr = givenCoords[x]
        cgr *= -1
        cf = coords[x]
        dc = (cgr-cf[0],cgc-cf[1])
        # print((cgr,cgc),cf,dc)
        ds[x] = dc
    # print("deltas",ds)
    return ds

def verify():
    ds = calc_deltas()
    dsvs = set(ds.values())
    assert len(dsvs) == 1, set(dsvs)
    wanted = 2026
    fc = coords[wanted]
    dc = list(dsvs)[0]
    tc = (fc[0]+dc[0], fc[1]+dc[1])
    print((tc[1], -tc[0]))

verify()
