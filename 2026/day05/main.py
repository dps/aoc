import math
acts = [b[1:-1] for b in open("input").readline().split()]


def press(val, act):
    if "->" in act:
        out = val.replace(*act.split("->"))
    elif act[0] == "*":
        out = str(int(val) * int(act[1:]))
    elif act[0] == "/":
        out = str(int(val) // int(act[1:]))
    elif act == "oct":
        out = f"{int(val):o}"
    elif act == "bksp":
        out = val[:-1]
    else:
        out = act if val == "0" else val + act
    return out or "0"


def solve(max_presses=None, max_len=None):
    seen = frontier = {"0"}
    presses = 0
    while frontier and presses != max_presses:
        frontier = {
            nxt
            for val in frontier
            for act in acts
            if len(nxt := press(val, act)) <= (max_len or math.inf)
        } - seen
        seen = seen | frontier
        presses += 1
    return sum({int(v) for v in seen})


print(solve(max_presses=3))
print(solve(max_len=4))
