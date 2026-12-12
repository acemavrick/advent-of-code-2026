# day 7, part 2
import re
from collections import defaultdict, deque

from gmpy2 import mpq

with open("input/7.dat", "r") as f:
    commands = [x.strip() for x in f.readlines()]


def category(a):
    if "is at" in a:
        return 1
    if "from" in a:
        return 2
    if "between" in a:
        return 3
    else:
        raise ValueError("couldn't categorize line", a)


commands.sort(key=category)

points = {}
q = deque(commands)
cache = set()
while q:
    line = q.popleft()
    cat = category(line)
    key = None
    try:
        match cat:
            case 1:
                key, coords = line.split(" is at ")
                coords = tuple(map(int, coords.split(",")))
                points[key] = coords
            case 2:
                res = re.match(
                    r"([A-Z]+) is ([+-]?[0-9]+\,[+-]?[0-9]+) from ([A-Z]+)", line
                )
                assert res, line
                key, delta, a = res.groups()
                delta = tuple(map(int, delta.split(",")))
                if (a in points) and (key not in points):
                    points[key] = tuple(x + y for x, y in zip(delta, points[a]))
                elif (key in points) and (a not in points):
                    points[a] = tuple(-x + y for x, y in zip(delta, points[key]))
                elif (key not in points) and (a not in points):
                    raise KeyError
            case 3:
                res = re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line)
                assert res
                k, a, b = res.groups()
                ki, ai, bi = k in points, a in points, b in points
                if ai and bi and not ki:
                    points[k] = tuple(
                        (x + y) // 2 for x, y in zip(points[a], points[b])
                    )
                elif ki and ai and not bi:
                    points[b] = tuple(2 * x - y for x, y in zip(points[k], points[a]))
                elif ki and bi and not ai:
                    points[a] = tuple(2 * x - y for x, y in zip(points[k], points[b]))
                elif sum((ki, ai, bi)) < 2:
                    raise KeyError
        cache.clear()
    except KeyError:
        q.append(line)
        if line in cache:
            break
        cache.add(line)

cache.clear()
insMap = defaultdict(set)
i = 0
while i < len(q):
    line = q.popleft()
    match category(line):
        case 2:
            res = re.match(
                r"([A-Z]+) is ([+-]?[0-9]+\,[+-]?[0-9]+) from ([A-Z]+)", line
            )
            assert res
            k, delta, a = res.groups()
            delta = tuple(map(int, delta.split(",")))
            insMap[k].add(("FROM", delta, a))
            insMap[a].add(("FROM", tuple(-x for x in delta), k))
        case 3:
            res = re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line)
            assert res
            k, a, b = res.groups()
            insMap[k].add(("BETW", *sorted((a, b))))
    q.append(line)
    i += 1


### manual searching
def search(kw):
    for x in commands:
        sp = x.split()
        if any(x in sp for x in kw):
            pass
            print(x)


# kw = ["MFPM", "DPKR", "X"]
skw = ["JJDVJ", "RVF"]
# search(skw)


## printout
def printoutinsmap(insMap):
    for k in insMap:
        print(k)
        for ins in insMap[k]:
            print(f"\t{ins[0]}", end=": ")
            match ins[0]:
                case "FROM":
                    print(
                        ins[2] + str(points[ins[2]] if ins[2] in points else ""),
                        "+",
                        ins[1],
                    )
                case "BETW":
                    [
                        print(f"{p}{points[p] if p in points else ''}", end=" ")
                        for p in ins[1:]
                    ]
                    print()


def magic1(insMap, points):
    found = []
    for ck in insMap:
        sofar = set([ck])
        for ck2 in insMap:
            if ck2 == ck:
                continue
            if len(insMap[ck] & insMap[ck2]) > 0:
                sofar.add(ck2)
        found.append(sofar)

    for k in insMap:
        betw = [set(ins[1:]) for ins in insMap[k] if ins[0] == "BETW"]

        for i, a in enumerate(betw):
            for b in betw[i + 1 :]:
                if len(a & b) == 1:
                    equiv = a ^ b
                    if len(equiv) == 2:
                        found.append(equiv)

    byc = defaultdict(set)

    for k, p in points.items():
        byc[p].add(k)

    for s in byc.values():
        if len(s) > 1:
            found.append(s)

    for k, instructions in insMap.items():
        for ins in instructions:
            match ins:
                case ("BETW", a, b):
                    if a == b or k == a or k == b:
                        found.append({k, a, b})

                case ("FROM", delta, a):
                    if delta == (0, 0):
                        found.append({k, a})

    # merge them
    # ideally UF but like
    while True:
        todel = set()
        for i, x in enumerate(found):
            if i in todel:
                continue
            for ii in range(i + 1, len(found)):
                if x & found[ii]:
                    x.update(found[ii])
                    todel.add(ii)
        if len(todel) == 0:
            break
        for i in sorted(todel, reverse=True):
            del found[i]

    equatMap = {}
    for s in found:
        main = sorted(s)[0]
        for x in s:
            equatMap[x] = main

    return equatMap


def magic2(insmap, eqmap):
    def equiv(p):
        return eqmap.get(p, p)

    compIns = defaultdict(set)

    for k, myins in insmap.items():
        for ins in myins:
            match ins:
                case ("FROM", delta, a):
                    compIns[equiv(k)].add(("FROM", delta, equiv(a)))
                case ("BETW", a, b):
                    compIns[equiv(k)].add(("BETW", *sorted((equiv(a), equiv(b)))))

    return compIns


def magic3(insMap, points):
    while True:
        oldlen = len(points)

        for k, instructions in insMap.items():
            for ins in instructions:
                match ins:
                    case ("FROM", delta, a):
                        if a in points and k not in points:
                            points[k] = tuple(x + y for x, y in zip(points[a], delta))
                        elif k in points and a not in points:
                            points[a] = tuple(x - y for x, y in zip(points[k], delta))

                    case ("BETW", a, b):
                        ki, ai, bi = k in points, a in points, b in points

                        if ai and bi and not ki:
                            points[k] = tuple(
                                (x + y) // 2 for x, y in zip(points[a], points[b])
                            )
                        elif ki and ai and not bi:
                            points[b] = tuple(
                                2 * x - y for x, y in zip(points[k], points[a])
                            )
                        elif ki and bi and not ai:
                            points[a] = tuple(
                                2 * x - y for x, y in zip(points[k], points[b])
                            )

        if len(points) == oldlen:
            break


def magic4(insMap, points):
    def getdelta(a, c):
        if a == c:
            return (0, 0)

        if a in points and c in points:
            return tuple(x - y for x, y in zip(points[a], points[c]))

        q = deque([(a, (0, 0))])
        visited = {a}

        while q:
            curr, offset = q.popleft()

            if curr == c:
                return offset

            for ins in insMap.get(curr, set()):
                match ins:
                    case ("FROM", delta, origin):
                        if origin not in visited:
                            visited.add(origin)
                            newoffset = tuple(x + y for x, y in zip(offset, delta))
                            q.append((origin, newoffset))

        return None

    stuff = defaultdict(set)

    for k, inst in insMap.items():
        betw = [ins[1:] for ins in inst if ins[0] == "BETW"]

        for a, b in betw:
            delta = getdelta(a, b)

            if delta is not None:
                assert all(x % 2 == 0 for x in delta)

                half = tuple(x // 2 for x in delta)

                stuff[k].add(("FROM", half, b))
                stuff[b].add(("FROM", tuple(-x for x in half), k))

                stuff[a].add(("FROM", half, k))
                stuff[k].add(("FROM", tuple(-x for x in half), a))

        for i, (a, b) in enumerate(betw):
            for c, d in betw[i + 1 :]:
                for p, q, r, s in (
                    (a, c, d, b),
                    (a, d, c, b),
                    (b, c, d, a),
                    (b, d, c, a),
                ):
                    # p-q = r-s
                    delta = getdelta(p, q)

                    if delta is not None:
                        stuff[r].add(("FROM", delta, s))
                        stuff[s].add(("FROM", tuple(-x for x in delta), r))

    changed = False

    for k, inst in stuff.items():
        new = inst - insMap.get(k, set())

        if new:
            insMap[k].update(new)
            changed = True

    return changed


smth = {k: k for k in insMap}

while True:
    oldL = len(points)
    emap = magic1(insMap, points)

    for k, p in list(points.items()):
        canon = emap.get(k, k)
        if canon in points:
            assert points[canon] == p
        points[canon] = p

    compIns = magic2(insMap, emap)

    for k in smth:
        smth[k] = emap.get(smth[k], smth[k])

    magic3(compIns, points)
    changed = magic4(compIns, points)

    print(len(insMap), "->", len(compIns), "| Known:", oldL, "->", len(points))

    if compIns == insMap and len(points) == oldL and not changed:
        break

    insMap = compIns


def magic5(insm, pts):
    # magic is just linear algebra (gaussian)
    # food for thought

    names = set(insMap)

    for instructions in insMap.values():
        for ins in instructions:
            match ins:
                case ("FROM", delta, a):
                    names.add(a)
                case ("BETW", a, b):
                    names.update((a, b))

    idx = {k: i for i, k in enumerate(sorted(names))}
    inv = {i: k for k, i in idx.items()}
    n = len(idx)

    # cols: <- locs -> | x y
    # rows: instructions
    mat = []
    for k, insSet in insMap.items():
        for ins in insSet:
            row = [0] * (n + 2)
            match ins:
                case ("FROM", delta, a):
                    if k > a:
                        continue
                    row[idx[k]] += 1
                    row[idx[a]] -= 1
                    row[-2], row[-1] = delta
                case ("BETW", a, b):
                    row[idx[k]] += 2
                    row[idx[a]] -= 1
                    row[idx[b]] -= 1
            mat.append(row)

    for k, (x, y) in points.items():
        if k not in idx:
            continue
        row = [0] * (n + 2)
        row[idx[k]] = 1
        row[-2:] = [x, y]
        mat.append(row)

    def swap(ai, bi):
        if ai == bi:
            return
        mat[ai], mat[bi] = mat[bi], mat[ai]

    def scaled(i, a):
        return [x * a for x in mat[i]]

    def scale(i, a):
        mat[i] = scaled(i, a)

    def addTo(baseI, row):
        mat[baseI] = [a + b for a, b in zip(mat[baseI], row)]

    def printMat():
        for x in mat:
            for y in x:
                print(y, end=" ")
            print()

    mat = [[mpq(x) for x in row] for row in mat]

    nrows = len(mat)
    ncols = len(mat[0])
    print(nrows, "x", ncols)

    ri = 0

    for ci in range(ncols - 2):
        print(ri, ci, end="\r")
        if ri == nrows:
            break

        piv = next((r for r in range(ri, nrows) if mat[r][ci]), None)
        if piv is None:
            continue
        swap(ri, piv)

        scale(ri, 1 / mat[ri][ci])

        for rii in range(nrows):
            if rii != ri:
                addTo(rii, scaled(ri, -mat[rii][ci]))
        ri += 1

    for row in mat:
        nonzero = [i for i, v in enumerate(row[:-2]) if v]
        if len(nonzero) != 1:
            continue

        i = nonzero[0]
        p = tuple(int(v / row[i]) for v in row[-2:])
        points[inv[i]] = p

magic5(insMap, points)
print(points[smth.get("X")])
