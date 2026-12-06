inp = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

inp = inp.split("\n")
inp = [i.split("-") for i in inp if i]
inp = [[int(a), list(map(int, b.split(",")))] for a, b in inp]

d = {a:[] for a, b in inp}

for a, b in inp:
    for i in b:
        if i not in d:
            d[i] = []
        d[a].append(i)
        d[i].append(a)

gSize = round(len(d) ** 0.5)
l = [[0] * gSize for _ in range(gSize)]

used = set()

for i in d:
    if len(d[i]) == 2:
        l[0][0] = i
        l[0][1] = d[i][0]
        l[1][0] = d[i][1]
        used.add(i)
        used.add(d[i][0])
        used.add(d[i][1])
        break

for i in range(2, gSize):
    cand = d[l[0][i-1]]
    for j in cand:
        if len(d[j]) < 4 and j not in used:
            l[0][i] = j
            used.add(j)
for i in range(2, gSize):
    cand = d[l[i-1][0]]
    for j in cand:
        if len(d[j]) < 4 and j not in used:
            l[i][0] = j
            used.add(j)

for i in range(1, gSize):
    for j in range(1, gSize):
        for k in d[l[i][j-1]]:
            if k in d[l[i-1][j]] and k not in used:
                l[i][j] = k
                used.add(k)

print(l[gSize // 2][gSize // 2])