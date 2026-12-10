from utils import *

D = [line.strip() for line in open("input")]
grids = bundles(D)

score = 1
for grid in grids:
  G,w,h,robots = grid_from_strs(grid, find="@")
  s = 0

  def bfs(robot):
    global G
    start = robot
    visited = set([start])
    Q = deque()
    Q.append((start,0))
    while Q:
      p,d = Q.popleft()
      visited.add(p)
      for q in grid_neighbors(p, w, h):
        if q not in visited:
          if G[q[1]][q[0]] == 'S':
            print(d+1)
            return d+1
          elif G[q[1]][q[0]] == '.':
            Q.append((q, d+1))
    return None


  for robot in robots:
    s += bfs(robot)

  score *= s

print(score)


