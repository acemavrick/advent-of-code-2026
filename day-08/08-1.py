with open("input/8.dat", "r") as f:
    seed = f.readline().strip().split(" ")[-1]
    start = int(f.readline().strip().split(" ")[-1])
    length = int(f.readline().strip().split(" ")[-1])

lenreq = start + length

toto = seed
i = 0
while len(toto) < lenreq:
    samp = toto[i:i+i+1]
    toto += samp[::-1]
    i += 1

pwd = toto[start-1:start-1+length]
print(pwd)