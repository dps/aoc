from utils import *

D = [line.strip() for line in open("input")]
grids = bundles(D)

part1 = 1
part2 = 1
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
            return d+1
          elif G[q[1]][q[0]] == '.':
            Q.append((q, d+1))
    return None

  for robot in robots:
    s += bfs(robot)

  part1 *= s

  s = 0

  def flood(p):
    dist = {p: 0}
    Q = deque([p])
    while Q:
      r = Q.popleft()
      for dd in RLUD.values():
        n = (r[0] + dd[0], r[1] + dd[1])
        if G[n[1]][n[0]] != '#' and n not in dist:
          dist[n] = dist[r] + 1
          Q.append(n)
    return dist

  end = []
  for r in robots:
    goals = [(x,y) for (x,y) in flood(r) if G[y][x] == 'S']
    assert len(goals) == 1, (r, goals)
    end.append(goals[0])
  end = tuple(end)

  # dist[i][cell] = steps for robot i alone to get from cell to its S
  dist = [flood(e) for e in end]

  def heuristic(p, end):
    return max(dist[i][r] for i,r in enumerate(p))

  def next_fn(p):
    res = []
    for dd in RLUD.values():
      newr = []
      moved = False
      for r in p:
        if G[r[1] + dd[1]][r[0] + dd[0]] != '#':
          newr.append((r[0] + dd[0], r[1] + dd[1]))
          moved = True
        else:
          newr.append(r)
      if moved:
        res.append((1, tuple(newr)))
    return res

  d, path = dynamic_a_star(next_fn, tuple(robots), end, heuristic)
  s += d

  part2 *= s

print("part 1:", part1)
print("part 2:", part2)
