
D = [line.strip() for line in open("input")]

# acc = acc + -8307176237772 if acc > 904114457416
# acc = acc + -646061430601 if acc < -6388536757290
# acc = acc + -83
# acc = -7186813543959 - acc

acc = 2026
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
        print(expr)
        acc = eval(expr)

print(acc)