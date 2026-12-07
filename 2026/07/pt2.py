inp = """

"""

inp = inp.split("\n")
inp = [i.split(" ") for i in inp if i]

isAt = []
isFrom = []
isBetween = []

for i in inp:
    if i[1] == "is" and i[2] == "at":
        isAt.append([i[0], int(i[3].split(",")[0]), int(i[3].split(",")[1])])
    elif i[1] == "is" and i[3] == "from":
        isFrom.append([i[0], i[4], int(i[2].split(",")[0]), int(i[2].split(",")[1])])
    elif i[1] == "is" and i[2] == "between":
        isBetween.append([i[0], i[3], i[5]])

import z3

solver = z3.Solver()

for a, b, c in isAt:
    solver.add(z3.Real(a+"x") == b)
    solver.add(z3.Real(a+"y") == c)

for a, b, c, d in isFrom:
    solver.add(z3.Real(a+"x") == z3.Real(b+"x") + c)
    solver.add(z3.Real(a+"y") == z3.Real(b+"y") + d)

for a, b, c in isBetween:
    solver.add(z3.Real(a+"x") - z3.Real(b+"x") == z3.Real(c+"x") - z3.Real(a+"x"))
    solver.add(z3.Real(a+"y") - z3.Real(b+"y") == z3.Real(c+"y") - z3.Real(a+"y"))
solver.check()
print(str(solver.model()[z3.Real("Xx")]) + "," + str(solver.model()[z3.Real("Xy")]))