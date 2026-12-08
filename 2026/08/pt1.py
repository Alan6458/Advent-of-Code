inp = """
Seed: abcde
Password start: 60
Password length: 8
"""

inp = inp.split("\n")
inp = [i for i in inp if i]

seed = inp[0].split(" ")[1]
pStart = int(inp[1].split(" ")[2])
pLen = int(inp[2].split(" ")[2])

n = 1
while len(seed) <= pStart + pLen:
    nSeed = seed
    nSeed += seed[n-1:n+n-1][::-1]
    n += 1
    seed = nSeed

print(seed[pStart-1:pStart+pLen-1])