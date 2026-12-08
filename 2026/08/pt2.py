inp = """
Seed: abcde
Password start: 60
Password length: 8
"""

from math import floor, sqrt

inp = inp.split("\n")
inp = [i for i in inp if i]

seed = inp[0].split(" ")[1]
pStart = int(inp[1].split(" ")[2]) + 100000000000000
pLen = int(inp[2].split(" ")[2])

r = [pStart + i for i in range(pLen)]

while any([i > len(seed) for i in r]):
    for i in range(len(r)):
        if r[i] > len(seed):
            n = r[i]
            n -= len(seed)
            # OEIS A128076
            t = floor((-1+sqrt(8*n-7))/2)
            n = round(2*(t+1)+(t*(t+1)/2-n))
            r[i] = n

print("".join([seed[i-1] for i in r]))