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


def process_limit(val, button):
    nval = process(val, button)
    return nval if nval < 10000 else val


visited = {0}
stack = [0]
while stack:
    val = stack.pop()

    for button in buttons:
        nval = process_limit(val, button)
        if nval in visited:
            continue
        visited.add(nval)
        stack.append(nval)

print(sum(visited))
