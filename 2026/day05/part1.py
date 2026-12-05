from itertools import product

data = [line.strip() for line in open("input")][0]
buttons = data.split(" ")

def calc(comb):
    val = "0"
    for button in comb:
        if val == "":
            val = "0"
        act = button[1:-1]
        if "->" in act:
            a,b = act.split("->")
            val = val.replace(a,b)
        elif act[0] == '*':
            val = str(int(val) * int(act[1]))
        elif act[0] == '/':
            val = str(int(val) // int(act[1]))
        elif act == 'oct':
            val = str(oct(int(val)))[2:]
        elif act == 'bksp':
            val = val[0:-1]
        else:
            if val == "0":
                val = act
            else:
                val = val+act
    if val == "":
        val = "0"

    return int(val)


vals = set()
def dfs(seq, n):
    global vals
    vals.add(calc(seq))
    if n == 3:
        return
    for b in buttons:
        dfs(seq + [b], n+1)

dfs([], 0)

print(sum(vals))
