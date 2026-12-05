inp = "[9] [*9] [/2] [1->9] [oct] [bksp]"

inp = inp.split(" ")

r = set([0])

inp.append("[none]")

def b(inst, n):
    if "*" in inst:
        return n * int(inst[2])
    if "[bksp]" == inst:
        return n // 10
    if "->" in inst:
        return int(str(n).replace(inst[1], inst[4]))
    if "[oct]" == inst:
        return int(oct(n)[2:])
    if "/" in inst:
        return n // int(inst[2])
    if "[none]" == inst:
        return n
    return n * 10 + int(inst[1])

for i in range(100):
    rNext = r.copy()
    for j in r:
        for k in inp:
            if len(str(b(k, j))) <= 4:
                rNext.add(b(k, j))
    r = rNext

print(sum(r))