inp = "vvvvvv"

s = "roygbv"

r = 0

for i in inp:
    r += 1
    while s[r % 6] != i:
        r += 1

print(r)