import os
import sys
import time

# usage: %d %d <day> <part> [-d, debug] [-s, use sample input]
day = f"{int(sys.argv[1]):02d}"
issample = '-s' in sys.argv
ipt = f"{int(sys.argv[1])}{'s' if issample else ''}"
part = f"{int(sys.argv[2])}"
flags = "-g -fsanitize=address,undefined" if "-d" in sys.argv else "-O2"
builtfp = f"build/{day}-{part}"

print("clearing old builds")
os.system(f"rm {builtfp}")
print("\ncompiling", flags)
resp = os.system(f"clang++ -std=c++20 {flags} day-{day}/{day}-{part}.cpp -o {builtfp}")
print()

if resp != 0:
    raise Exception("Compilation failed.")

print("running", ipt, "(sample)" if issample else "(actual)")
print("-"*3 + " starting " + "-"*3)
startTime = time.perf_counter()
resp = os.system(f"{builtfp} < input/{ipt}.dat")
endTime = time.perf_counter()
print("-"*3 + f" finished with code {resp} " + "-"*3)
print("finished in", endTime - startTime, "s")