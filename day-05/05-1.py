with open("input/5.dat", "r") as f:
    buttons = f.readline().strip().split(" ")


def process(val, button):
    button = button[1:-1]
    if button == "bksp":
        return val // 10
    if button == "oct":
        return int(oct(val)[2:])
    if "->" in button:
        a, b = map(int, button.split("->"))
        return int(str(val).replace(str(a), str(b)))
    if "*" in button:
        return val * int(button[1:])
    if "/" in button:
        return val // int(button[1:])
    return val * 10 + int(button)


poss = set()
for fir in buttons:
    for sec in buttons:
        for thir in buttons:
            val1 = process(0, fir)
            val2 = process(val1, sec)
            val3 = process(val2, thir)
            poss.add(val1)
            poss.add(val2)
            poss.add(val3)
print(sum(poss))
