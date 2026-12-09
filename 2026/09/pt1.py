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


inp = inp.split("\n")
inp = [list(i) for i in inp if i]

inpSize = len(inp)

changedNum = -1

while changedNum != 0:
    changedNum = 0
    for i in range(inpSize):
        for j in range(inpSize):
            if inp[i][j] != ".":
                continue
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
                inp[i][j] = "|"
                changedNum += 1
            if (du == False and dd == False and dl == True and dr == True) or (tl and tr):
                inp[i][j] = "-"
                changedNum += 1
            if (du == False and dd == True and dl == False and dr == True) or (td and tr):
                inp[i][j] = "F"
                changedNum += 1
            if (du == False and dd == True and dl == True and dr == False) or (td and tl):
                inp[i][j] = "7"
                changedNum += 1
            if (du == True and dd == False and dl == False and dr == True) or (tu and tr):
                inp[i][j] = "L"
                changedNum += 1
            if (du == True and dd == False and dl == True and dr == False) or (tu and tl):
                inp[i][j] = "J"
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