from utils import *

D = [line.strip() for line in open("input")]

# acc = acc + -8307176237772 if acc > 904114457416
# acc = acc + -646061430601 if acc < -6388536757290
# acc = acc + -83
# acc = -7186813543959 - acc

def part1(acc):
  for line in D:
      expr,cond = False, False
      do = False
      if "if" in line:
          expr,cond = line.split(" = ")[1].split(" if ")
          if eval(cond):
              do = True
      else:
          expr = line.split(" = ")[1]
          do = True

      if do:
          acc = eval(expr)
  return acc

print(part1(2026))

R = reversed(D)
accs = [(2026, 2026)] # inclusive (lo, hi) ranges
for line in R:
    expr, cond = None, None
    if "if" in line:
        expr, cond = line.split(" if ")
        expr = expr.split(" = ")[1]
    else:
        expr = line.split(" = ")[1]

    naccs = []
    n = ints(expr)[0]
    if expr.startswith("acc +"):
        for lo,hi in accs: # acc = y + n; y = acc - n
            naccs.append((lo - n, hi - n))
    else: #n - acc
    #y = n - acc
    #y -n = - acc  ; acc = -(y - n)  (flips the range)
        for lo,hi in accs:
            naccs.append((n - hi, n - lo))
    if cond != None:
        t = ints(cond)[0]
        ran, skipped = [], []
        if "<" in cond:
            for lo,hi in naccs: # line ran: acc < t
                ran.append((lo, min(hi, t - 1)))
            for lo,hi in accs: # line skipped: acc >= t
                skipped.append((max(lo, t), hi))
        else:
            for lo,hi in naccs: # line ran: acc > t
                ran.append((max(lo, t + 1), hi))
            for lo,hi in accs: # line skipped: acc <= t
                skipped.append((lo, min(hi, t)))
        naccs = ran + skipped

    # drop empty ranges, merge overlapping / touching ones
    accs = []
    for lo,hi in sorted(naccs):
        if lo > hi:
            continue
        if accs and lo <= accs[-1][1] + 1:
            accs[-1] = (accs[-1][0], max(accs[-1][1], hi))
        else:
            accs.append((lo, hi))
    print(len(accs))

total = 0
for lo,hi in accs:
    total += hi - lo + 1

print(total)
