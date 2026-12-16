from math import floor, sqrt

blocks = {}
charats = {}
idxtb = {}

with open("input/8.dat", "r") as f:
    seed = f.readline().strip().split(" ")[-1]
    start = int(f.readline().strip().split(" ")[-1])
    length = int(f.readline().strip().split(" ")[-1])

start += 100000000000000


def get_block(idx):
    if idx < len(seed):
        return -1
    if a := idxtb.get(idx, None):
        return a
    val = 1 + 4 * 2 * (idx - len(seed))
    valrt = floor(sqrt(val))
    while valrt > 0:
        n1, n2 = (1 + valrt) / 2, (1 - valrt) / 2
        mx = max(n1, n2)
        if mx == (out := floor(mx)):
            idxtb[idx] = out
            return out
        valrt -= 1
    return -1


def charat(idx):
    if idx < len(seed):
        return seed[idx]
    if a := charats.get(idx, None):
        return a
    bn = get_block(idx)
    offset = idx - len(seed) - bn * (bn - 1) // 2

    # construct block
    block = blocks.get(bn, None)
    if not block:
        block = ""
        for i in range(bn - 1, bn - 1 + bn):
            block += charat(i)
        blocks[bn] = block
    charats[idx] = block[::-1][offset]
    return charats[idx]


pwd = ""
for i in range(start - 1, start - 1 + length):
    pwd += charat(i)
print(pwd)

# sample: edebcaac
# sol: kpsctvwsckbtvwps (?)
