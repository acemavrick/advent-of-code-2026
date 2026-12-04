from math import ceil

with open("input/4.dat") as f:
    lines = [x.strip() for x in f.readlines()]


def shorten(seq: str):
    ls = len(seq)
    tok = ""
    for i in range(ls - 1):
        tok += seq[i]
        mult = ceil(ls / (i + 1))
        full = (tok * mult)[:ls]
        if full == seq:
            return tok
    return seq


def fillblanks(pool, comb, case: str) -> str:
    cptr = 0
    out = ""
    for i, val in enumerate(case):
        if val == "?":
            out += pool[comb[cptr]]
            cptr += 1
        else:
            out += val
    return out


qset = set("?")
totlen = 0
for case in lines:
    pool = set(case) - qset
    if len(pool) == 0:
        totlen += 1
        continue
    nb = case.count("?")
    if nb == 0:
        short = shorten(case)
        totlen += len(short)
        continue
    plis = list(pool)
    blanks = [0] * nb
    tot = len(pool) ** nb
    ct = 0
    poss = set()

    ptr = 0
    while ct < tot:
        cseq = fillblanks(plis, blanks, case)
        short = shorten(cseq)
        poss.add(short)
        ct += 1
        blanks[ptr] += 1
        if blanks[ptr] == len(pool):
            blanks[ptr] = 0
            ptr += 1
            while ptr < nb:
                blanks[ptr] += 1
                if blanks[ptr] == len(pool):
                    blanks[ptr] = 0
                    ptr += 1
                else:
                    break
            ptr = 0
    mnps = min(poss, key=lambda a: len(a))
    totlen += len(mnps)
print(totlen)
