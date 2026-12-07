inp = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

inp = inp.split("\n")
inp = [i.split(" ") for i in inp if i]

isAt = []
isFrom = []
isBetween = []

locs = {i[0]:[] for i in inp}

for i in inp:
    if i[1] == "is" and i[2] == "at":
        isAt.append([i[0], int(i[3].split(",")[0]), int(i[3].split(",")[1])])
    elif i[1] == "is" and i[3] == "from":
        isFrom.append([i[0], i[4], int(i[2].split(",")[0]), int(i[2].split(",")[1])])
    elif i[1] == "is" and i[2] == "between":
        isBetween.append([i[0], i[3], i[5]])

added = set()

for a, b, c in isAt:
    locs[a] = [b, c]
    added.add(a)

while not locs["SHOVEL"]:
    for a, b, c, d in isFrom:
        if b in locs and locs[b]:
            locs[a] = [locs[b][0] + c, locs[b][1] + d]
            added.add(a)
    for a, b, c in isBetween:
        if b in locs and c in locs and locs[b] and locs[c]:
            locs[a] = [(locs[b][0] + locs[c][0]) // 2, (locs[b][1] + locs[c][1]) // 2]
print(str(locs["SHOVEL"][0]) + "," + str(locs["SHOVEL"][1]))