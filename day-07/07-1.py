import re
from collections import deque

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
                assert res
                key, delta, origin = res.groups()
                delta = tuple(map(int, delta.split(",")))
                coords = points[origin]
                points[key] = tuple(x + y for x, y in zip(delta, coords))
            case 3:
                res = re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line)
                assert res
                key, a, b = res.groups()
                # should be clean division?
                points[key] = tuple((x + y) // 2 for x, y in zip(points[a], points[b]))
        cache.clear()
        continue
    except KeyError:
        if line in cache:
            break
        cache.add(line)
        q.append(line)

# print("not found:", cache)
print(points["SHOVEL"])
