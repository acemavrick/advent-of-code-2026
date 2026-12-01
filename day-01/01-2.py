# day 1 part 2
with open("input/1.dat") as f:
    nums = list(map(int, f.readlines()))
hist = dict(((x, nums.count(x)) for x in set(nums)))
asc = sorted(hist.keys(), key=lambda a: hist[a]) # only diff is sort order
print(asc[:3])
print(asc[0]*asc[1]*asc[2])