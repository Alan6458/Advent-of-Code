inp = "groovyyoyo"

s = "roygbv"

inp = "r" * inp.count("r") + "v" * inp.count("v") + "b" * inp.count("b") + "g" * inp.count("g") + "y" * inp.count("y") + "o" * inp.count("o")

r = 0

for i in inp:
    r += 1
    while s[r % 6] != i:
        r += 1

print(r)