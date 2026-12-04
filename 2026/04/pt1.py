inp = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

inp = inp.split("\n")
inp = [i for i in inp if i]

r = 0

for i in inp:
    for j in range(1, len(i) + 1):
        s = ["?" for _ in range(j)]
        done = True
        for k in range(len(i)):
            if s[k % j] == i[k]:
                pass
            elif s[k % j] == "?" and i[k] != "?":
                s[k % j] = i[k]
            elif s[k % j] != "?" and i[k] == "?":
                pass
            elif s[k % j] != "?" and i[k] != s[k % j] and i[k] != "?":
                done = False
                break
        if done:
            r += j
            break

print(r)