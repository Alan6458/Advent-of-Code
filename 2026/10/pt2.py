inp = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

import heapq

inp = inp.split("\n\n")
inp = [[list(j) for j in i.split("\n") if j] for i in inp if i]

def tuplefy(rl):
    rtn = []
    for i, j in rl:
        rtn.append(i)
        rtn.append(j)
    return tuple(rtn)

r = 1

for mn, m in enumerate(inp):
    rl = []
    sl = []
    for i in range(len(m)):
        for j in range(len(m[i])):
            if m[i][j] == "@":
                rl.append([i, j])
            if m[i][j] == "S":
                sl.append([i, j])

    asl = []
    mincs = {}
    heapq.heapify(asl)
    heapq.heappush(asl, [0, [[i, j] for i, j in rl]])
    while 1:
        (cs, nrl) = heapq.heappop(asl)
        if all([nrl[i][0] == sl[i][0] and nrl[i][1] == sl[i][1] for i in range(len(sl))]):
            r *= cs
            break
        for a, b in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nnrl = []
            ndist = 0
            for i, j in nrl:
                if m[i + a][j + b] == "#":
                    nnrl.append([i, j])
                else:
                    nnrl.append([i + a, j + b])
            tnnrl = tuplefy(nnrl)
            if tnnrl not in mincs or mincs[tnnrl] > cs + 1:
                mincs[tnnrl] = cs + 1
                heapq.heappush(asl, [cs + 1, nnrl])

print(r)