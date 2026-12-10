from utils import *

D = [line.strip() for line in open("input")]
grids = bundles(D)

score = 1
for grid in grids:
  G,w,h,robots = grid_from_strs(grid, find="@")
  s = 0

  def bfs(robots):
    global G
    start = robots
    visited = set([start])
    Q = deque()
    Q.append((start,0))
    while Q:
      p,d = Q.popleft()
      if (all(G[y][x] == 'S' for (x,y) in p)):
        return d
      visited.add(p)

      for dd in RLUD.values():
        newr = []
        moved = False
        for r in p:
          if G[r[1] + dd[1]][r[0] + dd[0]] != '#':
            newr.append((r[0] + dd[0], r[1] + dd[1]))
            moved = True
          else:
            newr.append(r)
        newr = tuple(newr)
        if moved and newr not in visited:
          Q.append((newr, d+1))
          visited.add(newr)
    return None

  s += bfs(tuple(robots))

  score *= s

print(score)


