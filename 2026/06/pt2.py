inp = """

"""

from numpy import rot90

gl = [[1, 47, 30], [2, 29, 59], [3, 56, 35]]
goal = 2026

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

gl = sorted(gl)

def c(l, gl, goal):
    r = []

    for i in range(len(l)):
        for j in range(len(l)):
            if l[i][j] in [gl[0][0], gl[1][0], gl[2][0], 3, goal]:
                r.append([l[i][j], i, j])

    r = sorted(r)

    t = True
    
    for i in range(2):
        for j in range(1, 3):
            if r[i + 1][j] - r[i][j] != gl[i + 1][j] - gl[i][j]:
                t = False

    if not t:
        return False

    add1 = gl[0][1] - r[0][1]
    add2 = gl[0][2] - r[0][2]

    print(str(r[3][1] + add1) + "," + str(r[3][2] + add2))

    return True

for i in range(4):
    l = rot90(l)
    l1 = l[::-1]
    l2 = [i[::-1] for i in l]
    l3 = [i[::-1] for i in l[::-1]]

    if c(l, gl, goal) or c(l1, gl, goal) or c(l2, gl, goal) or c(l3, gl, goal):
        break