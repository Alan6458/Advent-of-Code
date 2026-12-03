inp = """
#######
#######
#######
#######
#######
#######
#######
"""

inp = inp.split("\n")
inp = [list(i) for i in inp if i]

r = 0

for i in range(len(inp)):
    for j in range(len(inp)):
        for k in range(1, len(inp)):
            if k + i == len(inp) or k + j == len(inp):
                break
            for l in range(0, k):
                if inp[i][j + l] == "#" and inp[i + k - l][j] == "#" and inp[i + k][j + k - l] == "#" and inp[i + l][j + k] == "#":
                    r += 1

print(r)