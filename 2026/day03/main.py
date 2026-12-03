from utils import *

G = [line.strip() for line in open("input")]

w = len(G[0])
h = len(G)

total = 0
for y in range(h):
    poses = [x for x in range(w) if G[y][x] == '#']
    ps = list(permutations(poses, 2))
    for pair in ps:
        if pair[0] > pair[1]:
            continue
        d = pair[1] - pair[0]
        yy = y + d
        if yy >= h:
            continue
        if G[yy][pair[0]] == '#' and G[yy][pair[1]] == '#':
            total += 1

print(total)

# Part 2

trees = []
ts = set()
for y in range(h):
    poses = [(x, y) for x in range(w) if G[y][x] == '#']
    trees.extend(poses)
    for p in poses:
        ts.add(p)

pairs = list(combinations(trees, 2))
total = 0

for p in list(pairs):
    if not (p[0][0] < p[1][0] and p[0][1] <= p[1][1]):
        continue

    dx = p[1][0] - p[0][0]
    dy = p[1][1] - p[0][1]

    if (((p[1][0] - dy, p[1][1] + dx) in ts) and
        ((p[1][0] - dy - dx, p[1][1] + dx - dy) in ts)):
        total += 1


print(total)