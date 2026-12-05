inp = "[9] [*9] [/2] [1->9] [oct] [bksp]"

inp = inp.split(" ")

r = set()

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

for i in range(len(inp)):
    for j in range(len(inp)):
        for k in range(len(inp)):
            r.add(b(inp[k], b(inp[j], b(inp[i], 0))))

print(sum(r))