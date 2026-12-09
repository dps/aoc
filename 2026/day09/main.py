from utils import *

D = [line.strip() for line in open("input")]
G,w,h,_ = grid_from_strs(D)

G[0][0] = 'F'

while True:
  changed = False
  for R in range(h):
    for C in range(w):
      if G[R][C] == '.':
        a,b,l,r = True, True, True, True
        A,B,L,rr = None, None, None, None
        try:
          A = G[R-1][C]
        except:
          pass
        try:
          B = G[R+1][C]
        except:
          pass
        try:
          L = G[R][C-1]
        except:
          pass
        try:
          rr = G[R][C+1]
        except:
          pass


        if R == 0:
          a = False
        if R == h-1:
          b = False
        if C == 0:
          l = False
        if C == w-1:
          r = False
        if R>0 and (G[R-1][C] == '#' or G[R-1][C] == '-' or G[R-1][C] == 'J' or G[R-1][C] == 'L'):
          a = False
        if R<(h-1) and (G[R+1][C] == '#' or G[R+1][C] == '-' or G[R+1][C] == '7' or G[R+1][C] == 'F'):
          b = False
        if C>0 and (G[R][C-1] == '#' or G[R][C-1] == '|' or G[R][C-1] == '7' or G[R][C-1] == 'J'):
          l = False
        if C<(w-1) and (G[R][C+1] == '#' or G[R][C+1] == '|' or G[R][C+1] == 'L' or G[R][C+1] == 'F'):
          r = False
        if sum([a,b,l,r]) == 2:
          changed = True
          if a and b:
            G[R][C] = '|'
          if a and r:
            G[R][C] = 'L'
          if a and l:
            G[R][C] = 'J'
          if l and r:
            G[R][C] = '-'
          if b and r:
            G[R][C] = 'F'
          if b and l:
            G[R][C] = '7'
        if (L == 'F' or L == 'L' or L == '-') and (rr == '-' or rr == '7' or rr == 'J'):
          G[R][C] = '-'
          changed = True
        if (A == 'F' or A == '|' or A == '7') and (B == '|' or B == 'J' or B == 'L'):
          G[R][C] = '|'
          changed = True
        if (L == 'F' or L == 'L' or L == '-') and (B == '|' or B == 'J' or B == 'L'):
          G[R][C] = '7'
          changed = True
        if (rr == '-' or rr == '7' or rr == 'J') and (B == '|' or B == 'J' or B == 'L'):
          G[R][C] = 'F'
          changed = True
        if (A == 'F' or A == '|' or A == '7') and (rr == '-' or rr == '7' or rr == 'J'):
          G[R][C] = 'L'
          changed = True
        if (A == 'F' or A == '|' or A == '7') and (L == 'F' or L == 'L' or L == '-'):
          G[R][C] = 'J'
          changed = True
  if not changed:
    break

def score(grid):
  w,h = len(grid[0]), len(grid)
  total = 0
  base = {'|':2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.':0, '#':0}
  for R in range(h):
    for C in range(w):
      total += base[grid[R][C]] * (1 + R + 1000 * C)
  return total


print(score(G))
print_grid(G)
grid = deepcopy(G)

unks = Counter("".join(flatten(G)))['.']
print(unks)

def try_walk(grid):
  # True iff the pipe starting at (0,0) is a single closed loop through every non-# cell
  w,h = len(grid[0]), len(grid)
  dirs = {'|': [(-1,0),(1,0)], '-': [(0,-1),(0,1)], 'F': [(1,0),(0,1)],
          '7': [(1,0),(0,-1)], 'L': [(-1,0),(0,1)], 'J': [(-1,0),(0,-1)]}
  need = sum(1 for row in grid for c in row if c != '#')
  y,x = 0,0
  dy,dx = dirs[grid[0][0]][0]
  steps = 0
  while True:
    y,x = y+dy, x+dx
    steps += 1
    if not (0 <= y < h and 0 <= x < w) or grid[y][x] not in dirs:
      return False
    outs = dirs[grid[y][x]]
    if (-dy,-dx) not in outs:
      return False
    if (y,x) == (0,0):
      return steps == need
    if steps > need:
      return False
    dy,dx = outs[0] if outs[1] == (-dy,-dx) else outs[1]

def dfs(n,rem_unks):
  global grid
  x = n % w
  y = n // w
  if rem_unks == 0:
    if try_walk(grid):
      print(score(grid))
    return
  if n >= w * h:
    return
  if grid[y][x] != '.':
    dfs(n+1, rem_unks)
  else:
    possibles = {'-', '|', '7', 'L', 'J', 'F'}
    A,B,L,R = None, None, None, None
    try:
      A = grid[y-1][x]
    except:
      pass
    try:
      B = grid[y+1][x]
    except:
      pass
    try:
      L = grid[y][x-1]
    except:
      pass
    try:
      R = grid[y][x+1]
    except:
      pass
    if (L == '-' or L == 'L' or L == 'F'):
      possibles -= {'|', 'L', 'F'}
    if (L == '#' or L == '|' or L == '7' or L == 'J'):
      possibles -= {'-', '7', 'J'}
    if (R == '-' or R == '7' or R == 'J'):
      possibles -= {'|', '7', 'J'}
    if (R == '#' or R == '|' or R == 'L' or R == 'F'):
      possibles -= {'-', 'L', 'F'}
    if (A == '|' or A == '7' or A == 'F'):
      possibles -= {'-', '7', 'F'}
    if (A == '#' or A == '-' or A == 'L' or A == 'J'):
      possibles -= {'|', 'L', 'J'}
    if (B == '|' or B == 'L' or B == 'J'):
      possibles -= {'-', 'L', 'J'}
    if (B == '#' or B == '-' or B == '7' or B == 'F'):
      possibles -= {'|', '7', 'F'}
    if y == 0:
      possibles -= {'|', 'L', 'J'}
    if y == h-1:
      possibles -= {'|', '7', 'F'}
    if x == 0:
      possibles -= {'-', '7', 'J'}
    if x == w-1:
      possibles -= {'-', 'L', 'F'}
    for possible in possibles:
      grid[y][x] = possible
      dfs(n+1, rem_unks-1)
      grid[y][x] = '.'


dfs(0,unks)