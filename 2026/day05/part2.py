from itertools import product
import sys
sys.setrecursionlimit(100000)

data = [line.strip() for line in open("input")][0]

buttons = data.split(" ")

vals = set()
DP = set()

def dfs(val):
    if val in DP:
        return
    DP.add(val)
    nval = val
    for button in buttons:
        act = button[1:-1]
        if "->" in act:
            a,b = act.split("->")
            nval = val.replace(a,b)
        elif act[0] == '*':
            nval = str(int(val) * int(act[1]))
        elif act[0] == '/':
            nval = str(int(val) // int(act[1]))
        elif act == 'oct':
            nval = str(oct(int(val)))[2:]
        elif act == 'bksp':
            nval = val[0:-1]
            if nval == '':
                nval = "0"
        else:
            if val == "0":
                nval = act
            else:
                nval = val + act

        if len(nval) > 4:
            continue
        vals.add(int(nval))
        
        dfs(nval)


dfs("0")
print(sum(vals))
