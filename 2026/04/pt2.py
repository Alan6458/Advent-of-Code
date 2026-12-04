inp = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

inp = inp.split("\n")
inp = [i for i in inp if i]
inp = "".join(inp)

r = 0

for j in range(1, len(inp) + 1):
    s = ["?" for _ in range(j)]
    done = True
    for k in range(len(inp)):
        if s[k % j] == inp[k]:
            pass
        elif s[k % j] == "?" and inp[k] != "?":
            s[k % j] = inp[k]
        elif s[k % j] != "?" and inp[k] == "?":
            pass
        elif s[k % j] != "?" and inp[k] != s[k % j] and inp[k] != "?":
            done = False
            break
    if done:
        r += j
        break

print(r)