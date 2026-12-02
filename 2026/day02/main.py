from collections import Counter

D = [line.strip() for line in open("input")]

order = "roygbv"

total = 0
pos = 0

for ch in D[0]:
    v = order.find(ch)
    steps = (v - pos) % len(order)
    if steps == 0:
        steps = len(order)
    total += steps
    pos = v

print(total)

# Part 2
order = "roygbv"

total = 0
c = Counter(D[0])
order = "rvbgyo"
torder = ""
for ch in order:
    if c[ch] > 0:
        torder += ch

for current in torder:
    total += (c[current]-1) * len(order)
    total += len(order) - 1

print(total)