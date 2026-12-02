# day 2, part 2
with open("input/2.dat", "r") as f:
    # reqd when testing against sample, bc sample for day 2 is on line 2
    # f.readline()
    pgm = f.readline().strip()

prior = "rvbgyo"
fmap = dict((x, pgm.count(x)) for x in set(pgm))
np = ""
for x in prior:
    np += x * fmap.get(x, 0)
print(np)

import importlib
follow = importlib.import_module("02-1").follow
print(follow(np))

