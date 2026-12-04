with open("input/4.dat") as f:
    barcode = f.read().replace("\n", "")

c2idx = {"?": 0, "r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
converted = [c2idx[c] for c in barcode]

for secl in range(1, len(barcode)):
    # gen sections
    secs = []
    for i in range(0, len(barcode), secl):
        secs.append(converted[i : i + secl])

    # sum
    invalid = False
    summed = [0] * secl
    for i in range(secl):
        constraint = 0
        for s in secs:
            if i >= len(s):
                continue
            if s[i] == 0:
                continue
            if constraint != 0 and constraint != s[i]:
                invalid = True
                break
            constraint = s[i]
        if invalid:
            break
        summed[i] = constraint
    if invalid:
        continue

    # now we have something that could potentially be a code
    print(secl)
    exit(0)

print("found nothing")
