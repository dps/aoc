from utils import *
sys.setrecursionlimit(1000000)

D = [line.strip() for line in open("input")]
G,w,h,_ = grid_from_strs(D)

G[0][0] = 'F'

# which shapes have an opening on each side
UP, DOWN, LEFT, RIGHT = '|LJ', '|7F', '-7J', '-LF'
dirs = {'|': [(-1,0),(1,0)], '-': [(0,-1),(0,1)], 'F': [(1,0),(0,1)],
        '7': [(1,0),(0,-1)], 'L': [(-1,0),(0,1)], 'J': [(-1,0),(0,-1)]}
need = sum(1 for row in G for c in row if c != '#')

def at(G, R, C):
  # off the grid counts as a wall
  return G[R][C] if 0 <= R < h and 0 <= C < w else '#'

def count_unks(G):
  return sum(row.count('.') for row in G)

def fill_forced(G):
  while True:
    changed = False
    for R in range(h):
      for C in range(w):
        if G[R][C] == '.':
          A,B,L,rr = at(G,R-1,C), at(G,R+1,C), at(G,R,C-1), at(G,R,C+1)
          # could this cell still open towards each side?
          a = A == '.' or A in DOWN
          b = B == '.' or B in UP
          l = L == '.' or L in RIGHT
          r = rr == '.' or rr in LEFT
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
          if L in RIGHT and rr in LEFT:
            G[R][C] = '-'
            changed = True
          if A in DOWN and B in UP:
            G[R][C] = '|'
            changed = True
          if L in RIGHT and B in UP:
            G[R][C] = '7'
            changed = True
          if rr in LEFT and B in UP:
            G[R][C] = 'F'
            changed = True
          if A in DOWN and rr in LEFT:
            G[R][C] = 'L'
            changed = True
          if A in DOWN and L in RIGHT:
            G[R][C] = 'J'
            changed = True
    if not changed:
      break

fill_forced(G)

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

unks = count_unks(G)
print(unks)

def try_walk(grid):
  # True if the pipe starting at (0,0) is a single closed loop through every non-# cell
  y,x = 0,0
  dy,dx = dirs[grid[0][0]][0]
  steps = 0
  while True:
    y,x = y+dy, x+dx
    steps += 1
    if at(grid,y,x) not in dirs:
      return False
    outs = dirs[grid[y][x]]
    if (-dy,-dx) not in outs:
      return False
    if (y,x) == (0,0):
      return steps == need
    if steps > need:
      return False
    dy,dx = outs[0] if outs[1] == (-dy,-dx) else outs[1]

def early_loop(grid):
  # True if some pipes already form a closed loop that misses cells, or a pipe runs into a dead end
  seen = set()
  for sy in range(h):
    for sx in range(w):
      if grid[sy][sx] not in dirs or (sy,sx) in seen:
        continue
      seen.add((sy,sx))
      y,x = sy,sx
      dy,dx = dirs[grid[sy][sx]][0]
      steps = 0
      while True:
        y,x = y+dy, x+dx
        steps += 1
        if at(grid,y,x) == '#':
          return True
        if grid[y][x] == '.':
          break
        outs = dirs[grid[y][x]]
        if (-dy,-dx) not in outs:
          return True
        if (y,x) == (sy,sx):
          if steps != need:
            return True
          break
        seen.add((y,x))
        dy,dx = outs[0] if outs[1] == (-dy,-dx) else outs[1]
  return False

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
    A,B,L,R = at(grid,y-1,x), at(grid,y+1,x), at(grid,y,x-1), at(grid,y,x+1)
    # a neighbor that opens towards us must be met; any other wall or pipe must not be
    if L in RIGHT:
      possibles -= {'|', 'L', 'F'}
    elif L != '.':
      possibles -= {'-', '7', 'J'}
    if R in LEFT:
      possibles -= {'|', '7', 'J'}
    elif R != '.':
      possibles -= {'-', 'L', 'F'}
    if A in DOWN:
      possibles -= {'-', '7', 'F'}
    elif A != '.':
      possibles -= {'|', 'L', 'J'}
    if B in UP:
      possibles -= {'-', 'L', 'J'}
    elif B != '.':
      possibles -= {'|', '7', 'F'}
    for possible in possibles:
      saved = deepcopy(grid)
      grid[y][x] = possible
      fill_forced(grid)
      if not early_loop(grid):
        dfs(n+1, count_unks(grid))
      grid = saved


dfs(0,unks)