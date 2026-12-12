inp = """
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""

inp = inp.split("\n\n\n")
inp = [i.split("\n\n") for i in inp if i]
ns = [i[0].split("\"")[1] for i in inp]
rm = [[j for j in i[1].split("\n") if j] for i in inp]
mm = [[j for j in i[2].split("\n") if j] for i in inp]

def t(m, ml, i, j, c, v, gi, gj):
    if i == gi and j == gj:
        return c
    v.add((i, j))
    r = -1
    for a, b in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        if i + a < 0 or i + a >= ml or j + b < 0 or j + b >= ml:
            continue
        if (i + a, j + b) in v:
            continue
        if m[i + a][j + b] == "#":
            continue
        n = t(m, ml, i + a, j + b, c + 1, v.copy(), gi, gj)
        if r == -1 or (n < r and n != -1):
            r = n
    return r

ml = len(mm[0])

fld = {}

for i in range(len(inp)):
    prs = []
    for a, b, c, d in [(0, ml // 2, ml - 1, ml // 2), (ml // 2, 0, ml // 2, ml - 1), (0, ml // 2, ml // 2, 0), (0, ml // 2, ml // 2, ml - 1), (ml - 1, ml // 2, ml // 2, 0), (ml - 1, ml // 2, ml // 2, ml - 1)]:
        prs.append(t(mm[i], ml, a, b, 1, set(), c, d))
    fld[ns[i]] = prs

def findDir(cfi, cfj, i, j, ni, nj):
    if cfi > i:
        if i > ni:
            return 0
        if j > nj:
            return 4
        if j < nj:
            return 5
    if cfi < i:
        if i < ni:
            return 0
        if j > nj:
            return 2
        if j < nj:
            return 3
    if cfj > j:
        if i > ni:
            return 3
        if i < ni:
            return 5
        if j > nj:
            return 1
    if cfj < j:
        if i > ni:
            return 2
        if i < ni:
            return 4
        if j < nj:
            return 1
    return -1

def isCompatible(a, b, nfldl):
    if a == 1:
        return any([nfldl[i] != -1 for i in [0, 2, 3]])
    if a == -1:
        return any([nfldl[i] != -1 for i in [0, 4, 5]])
    if b == 1:
        return any([nfldl[i] != -1 for i in [1, 2, 4]])
    if b == -1:
        return any([nfldl[i] != -1 for i in [1, 3, 5]])

def t2(m, ml, fld, cfi, cfj, i, j, gi, gj, gni, gnj, c, v):
    if (i, j) in v:
        return -1
    v.add((i, j))
    if i == gi and j == gj:
        rpval = fld[m[i][j]][findDir(cfi, cfj, i, j, gni, gnj)]
        if rpval != -1:
            return c + rpval
        else:
            return -1
    r = -1
    for a, b in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        fd = findDir(cfi, cfj, i, j, i + a, j + b)
        if fd == -1:
            continue
        npval = fld[m[i][j]][fd]
        if npval == -1:
            continue
        if i + a < 0 or i + a >= ml or j + b < 0 or j + b >= ml:
            continue
        if (i + a, j + b) in v:
            continue
        if not isCompatible(a, b, fld[m[i + a][j + b]]):
            continue
        n = t2(m, ml, fld, i, j, i + a, j + b, gi, gj, gni, gnj, c + npval, v.copy())
        if r == -1 or (n < r and n != -1):
            r = n
    return r

pmoves = [
    (-1, ml // 2, 0, ml // 2, ml - 1, ml // 2, ml, ml // 2),
    (ml // 2, -1, ml // 2, 0, ml // 2, ml - 1, ml // 2, ml),
    (-1, ml // 2, 0, ml // 2, ml // 2, 0, ml // 2, -1),
    (-1, ml // 2, 0, ml // 2, ml // 2, ml - 1, ml // 2, ml),
    (ml, ml // 2, ml - 1, ml // 2, ml // 2, 0, ml // 2, -1),
    (ml, ml // 2, ml - 1, ml // 2, ml // 2, ml - 1, ml // 2, ml)
]

for _ in range(9):
    nfld = {}
    for i in range(len(inp)):
        prs = []
        for a, b, c, d, e, f, g, h in pmoves:
            prs.append(t2(rm[i], ml, fld, a, b, c, d, e, f, g, h, 0, set()))
        nfld[ns[i]] = prs
    fld = nfld

print(fld["T"][1] - 1)