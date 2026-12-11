inp = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

inp = inp.split("\n")
inp = [i for i in inp if i][::-1]

msl = [[2026, 2026]]

for i in inp:
    nmsl = []
    for mso in msl:
        ms = mso.copy()
        pms = ms.copy()
        if "+" in i:
            n = int(i.split(" ")[4])
            for j, v in enumerate(ms):
                ms[j] = v - n
        elif "-" in i:
            n = int(i.split(" ")[2])
            for j, v in enumerate(ms):
                ms[j] = n - v
        ms = sorted(ms)
        if "if" not in i:
            nmsl.append(ms)
            continue
        if "if" in i:
            n = int(i.split(" ")[8])
            if "<" in i:
                if ms[0] < n:
                    nmsl.append([ms[0], min(ms[1], n - 1)])
                if pms[1] >= n:
                    nmsl.append([max(pms[0], n), pms[1]])
            if ">" in i:
                if pms[0] <= n:
                    nmsl.append([pms[0], min(pms[1], n)])
                if ms[1] > n:
                    nmsl.append([max(ms[0], n + 1), ms[1]])
    msl = [min(nmsl)]
    for a, b in sorted(nmsl)[1:]:
        if a <= msl[-1][1] + 1:
            msl[-1][1] = b
        else:
            msl.append([a, b])

print(sum([j - i + 1 for i, j in msl]))