inp = """
#####
#####
#####
#####
#####
"""

inp = inp.split("\n")
inp = [list(i) for i in inp if i]

r = 0

for i in range(len(inp)):
    for j in range(len(inp)):
        for k in range(1, len(inp)):
            if k + i == len(inp) or k + j == len(inp):
                break
            if inp[i][j] == "#" and inp[i + k][j] == "#" and inp[i + k][j + k] == "#" and inp[i][j + k] == "#":
                r += 1

print(r)