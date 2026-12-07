import sympy as sp

D = [line.strip() for line in open("input")]

xs = {}
ys = {}
def X(name):
  if name not in xs:
    xs[name] = sp.Symbol(f"{name}_x")
  return xs[name]

def Y(name):
  if name not in ys:
    ys[name] = sp.Symbol(f"{name}_y")
  return ys[name]

xeqs = []
yeqs = []
for line in D:
  key, instr = line.split(" is ")
  if instr.startswith("at "):
    x, y = map(int, instr[3:].split(","))
    xeqs.append(sp.Eq(X(key), x))
    yeqs.append(sp.Eq(Y(key), y))
  elif instr.startswith("between "):
    l, r = instr[len("between "):].split(" and ")
    xeqs.append(sp.Eq(X(key), (X(l) + X(r)) / 2))
    yeqs.append(sp.Eq(Y(key), (Y(l) + Y(r)) / 2 ))
  else:
    d, other = instr.split(" from ")
    dx, dy = map(int, d.split(","))
    xeqs.append(sp.Eq(X(key) - X(other), dx))
    yeqs.append(sp.Eq(Y(key) - Y(other), dy))

xres = sp.linsolve(xeqs, list(xs.values()))
yres = sp.linsolve(yeqs, list(ys.values()))
xsol = dict(zip(xs, next(iter(xres))))
ysol = dict(zip(ys, next(iter(yres))))

def soln(key):
  return(xsol[key], ysol[key])

print(soln("SHOVEL"))
print(soln("X"))
