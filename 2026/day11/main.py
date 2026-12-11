from utils import *

D = [line.strip() for line in open("example")]

# acc = acc + -8307176237772 if acc > 904114457416
# acc = acc + -646061430601 if acc < -6388536757290
# acc = acc + -83
# acc = -7186813543959 - acc

acc = 415
for line in D:
    print(acc, line)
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

print(acc)

R = reversed(D)
accs = [2026]
for line in R:
    print(line)
    expr, cond = None, None
    if "if" in line:
        expr, cond = line.split(" if ")
        expr = expr.split(" = ")[1]
    else:
        expr = line.split(" = ")[1]

    oaccs = deepcopy(accs)
    naccs = []
    n = ints(expr)[0]
    if expr.startswith("acc +"):
        for i,acc in enumerate(accs): # acc = y + n; y = acc - n
            acc = acc - n
            naccs.append(acc)
    else: #n - acc
    #y = n - acc
    #acc - y = n ; acc = n + y
        for i,acc in enumerate(accs):
            acc = n + acc
            naccs.append(acc)
    accs = naccs
    if cond != None:
        accs.extend(oaccs)
    print(accs)


