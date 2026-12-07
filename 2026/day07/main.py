from utils import *

D = [line.strip() for line in open("input")]

instrs = {}
for line in D:
  key, instr = line.split(" is ")
  instrs[key] = instr

@cache
def traverse(key):
  i = instrs[key]
  print(key, i)
  if "at" in i:
    print(key, "at", tuple(map(int, i.split("at ")[1].split(","))))
    return tuple(map(int, i.split("at ")[1].split(",")))
  elif "between" in i:
    l,r = i.split("between ")[1].split(" and ")
    pl = traverse(l)
    pr = traverse(r)
    print(key, "between", pl, pr, (pr[0] + (pr[0] - pl[0])//2, pr[1] + (pr[1] - pl[1])//2))
    return (pl[0] + (pr[0] - pl[0])//2, pl[1] + (pr[1] - pl[1])//2) 
  elif "from" in i:
    d,ok = i.split(" from ")
    dx,dy = map(int, d.split(","))
    p = traverse(ok)
    print()
    return (p[0] + dx, p[1] + dy)


print(traverse("SHOVEL"))
