# day 2, part 1
def follow(pg):
    tot = c = 0
    path = "roygbv"
    for x in pg:
        next = path.index(x)
        tot += (next-c) % 6 or 6
        c = next
    return tot

if __name__=="__main__":
    with open("input/2.dat", "r") as f:
        pgm = f.readline().strip()
    print(follow(pgm))
    