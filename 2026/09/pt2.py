inp = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

import sys
sys.setrecursionlimit(1000000000)

inp = inp.split("\n")
inp = [list(i) for i in inp if i]

inpSize = len(inp)

changedNum = -1

def listAll(inp, inpSize, i, j, ei, ej):
    du, dd, dl, dr = True, True, True, True
    tu, td, tl, tr = False, False, False, False
    if i == 0:
        du = False
    if i == inpSize - 1:
        dd = False
    if j == 0:
        dl = False
    if j == inpSize - 1:
        dr = False
    if i == ei + 1 and j == ej:
        du = False
    if i == ei - 1 and j == ej:
        dd = False
    if i == ei and j == ej + 1:
        dl = False
    if i == ei and j == ej - 1:
        dr = False
    if du:
        if inp[i-1][j] in "#-LJ":
            du = False
        elif inp[i-1][j] in "|F7":
            tu = True
    if dd:
        if inp[i+1][j] in "#-F7":
            dd = False
        elif inp[i+1][j] in "|LJ":
            td = True
    if dl:
        if inp[i][j-1] in "#|7J":
            dl = False
        elif inp[i][j-1] in "-FL":
            tl = True
    if dr:
        if inp[i][j+1] in "#|FL":
            dr = False
        elif inp[i][j+1] in "-7J":
            tr = True
    if (du == True and dd == True and dl == False and dr == False) or (tu and td):
        return ["|"]
    if (du == False and dd == False and dl == True and dr == True) or (tl and tr):
        return ["-"]
    if (du == False and dd == True and dl == False and dr == True) or (td and tr):
        return ["F"]
    if (du == False and dd == True and dl == True and dr == False) or (td and tl):
        return ["7"]
    if (du == True and dd == False and dl == False and dr == True) or (tu and tr):
        return ["L"]
    if (du == True and dd == False and dl == True and dr == False) or (tu and tl):
        return ["J"]
    r = []
    if len([k for k in [tu, td, tl, tr] if k]) != 1:
        return []
    if tu:
        if dd:
            r.append("|")
        if dl:
            r.append("J")
        if dr:
            r.append("L")
    if td:
        if du:
            r.append("|")
        if dl:
            r.append("7")
        if dr:
            r.append("F")
    if tl:
        if du:
            r.append("J")
        if dd:
            r.append("7")
        if dr:
            r.append("-")
    if tr:
        if du:
            r.append("L")
        if dd:
            r.append("F")
        if dl:
            r.append("-")
    return r

def whereEnds(inp, inpSize, i, j, li, lj):
    if inp[i][j] != ".":
        match inp[i][j]:
            case "|":
                return whereEnds(inp, inpSize, i + (i-li), j, i, j)
            case "-":
                return whereEnds(inp, inpSize, i, j + (j-lj), i, j)
            case "F":
                return whereEnds(inp, inpSize, i + (lj - j), j + (li - i), i, j)
            case "7":
                return whereEnds(inp, inpSize, i + (j - lj), j + (i - li), i, j)
            case "L":
                return whereEnds(inp, inpSize, i + (j - lj), j + (i - li), i, j)
            case "J":
                return whereEnds(inp, inpSize, i + (lj - j), j + (li - i), i, j)
    if i == li and j == lj:
        if i > 0 and inp[i-1][j] in "|F7":
            return whereEnds(inp, inpSize, i-1, j, i, j)
        if i < inpSize - 1 and inp[i+1][j] in "|LJ":
            return whereEnds(inp, inpSize, i+1, j, i, j)
        if j > 0 and inp[i][j-1] in "-FL":
            return whereEnds(inp, inpSize, i, j-1, i, j)
        if j < inpSize - 1 and inp[i][j+1] in "-7J":
            return whereEnds(inp, inpSize, i, j+1, i, j)
    return (i, j)

while changedNum != 0:
    changedNum = 0
    for i in range(inpSize):
        for j in range(inpSize):
            if inp[i][j] != ".":
                continue
            w = whereEnds(inp, inpSize, i, j, i, j)
            la = listAll(inp, inpSize, i, j, w[0], w[1])
            if len(la) == 1:
                inp[i][j] = la[0]
                changedNum += 1


d = {
    "|":2,
    "-":3,
    "F":5,
    "7":7,
    "L":11,
    "J":13
}

r = 0
for i in range(len(inp)):
    for j in range(len(inp)):
        if inp[i][j] in d:
            r += (i + 1 + 1000 * j) * d[inp[i][j]]

print(r)