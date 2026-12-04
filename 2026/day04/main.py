from utils import *

data = [line.strip() for line in open("input")]

part2 = "".join(data)
data.append(part2)

results = []
for b in data:
    wf=False
    for i in range(1, len(b)):
        sub = b[0:i]
        found = True
        for j in range(len(b)):
            p = j%i
            s = sub[j%i]
            if s == '?' and b[j] != '?':
                s = b[j]
                sub = sub[0:p] + b[j] + sub[p+1:]
                assert(len(sub)==i)
            if b[j] != s and b[j] != '?': 
                found = False
                break
        if found:
            results.append(i)
            wf = True
            break
    if not wf:
        results.append(len(b))

print(sum(results[0:-1]), results[-1])
