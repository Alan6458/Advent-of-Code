inp = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

inp = inp.split("\n")
inp = [i for i in inp if i]
inp = [int(i) for i in inp]

c = {}

for i in inp:
    if i not in c:
        c[i] = 0
    c[i] += 1

z = list(c.items())

l = sorted(z, reverse=False, key=lambda i:i[1])

print(l[0][0] * l[1][0] * l[2][0])