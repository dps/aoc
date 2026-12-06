from utils import *

D = [line.strip() for line in open("input")]

G = defaultdict(set)
# 7-8
for line in D:
  s, cs = line.split("-")
  ds = list(map(int, cs.split(",")))
  s = int(s)
  G[s] |= set(ds)
  for d in ds:
    G[d] |= {s}


print(len(G))
graph = deepcopy(G)
fake_coords = {}
rev_coords = {}


visited = set()
top_edge = set()

def find_corners_and_edges():
  corners = set()
  edges = set()
  for n in G:
    if len(G[n]) == 2:
      corners.add(n)
    if len(G[n]) == 3:
      edges.add(n)
  return corners, edges

corners, edges = find_corners_and_edges()

center = None
for n in G:
  shorts = []
  for c in corners:
    d = len(find_shortest_path(G,n,c))
    shorts.append(d)
  if all(d == shorts[0] for d in shorts):
    center = n
    break

print("Part 1", center)

def outer_ring(ox, oy, top_left):
  global top_edge
  x,y = ox, oy
  s = top_left
  fake_coords[s] = (x, y)
  rev_coords[(x, y)] = s
  visited.add(s)
  right, down = G[s]
  if len(top_edge) and any(g in top_edge for g in graph[down]):
    right = down
  top_edge = set()

  frontier = right
  dx = 1
  dy = 0
  x += dx
  while frontier:
    fake_coords[frontier] = (x, y)
    rev_coords[(x, y)] = frontier
    if dx == 1 and dy == 0:
      top_edge.add(frontier)
    x = x + dx
    y = y + dy
    visited.add(frontier)
    f = frontier
    frontier = None
    for neighbor in G[f]:
      if neighbor in visited or (neighbor not in edges and neighbor not in corners):
        continue
      if neighbor in corners:
        if (dx, dy) == (1, 0):
          dx = 0
          dy = 1
        elif (dx, dy) == (0, 1):
          dx = -1
          dy = 0
        elif (dx, dy) == (-1, 0):
          dx = 0
          dy = -1

      frontier = neighbor
  assert(len(((G[rev_coords[(ox, oy+1)]] | G[rev_coords[(ox+1, oy)]]) - visited)) == 1)
  nxt = ((G[rev_coords[(ox, oy+1)]] | G[rev_coords[(ox+1, oy)]]) - visited).pop()
  fake_coords[nxt] = (ox+1, oy+1)
  rev_coords[(ox+1, oy+1)] = nxt
  return nxt, (ox+1, oy+1)


ntl, np = next(iter(corners)), (0, 0)

while ntl != center:
  ntl, np = outer_ring(np[0], np[1], ntl)

  # peel off the ring we just walked, ready for the next one in
  for n in visited:
    del(G[n])
    for g in G:
      G[g] -= {n}
  visited = set()
  corners, edges = find_corners_and_edges()

coords = {
  1: (47, 30),
  2: (29, 59),
  3: (56, 35),
}  # {1: (11,20), 2:(10,22), 3:(12,20)} #{1: (47,30), 2:(29,59), 3:(56,35)}

# Need to find a rotation / translation to map onto fake coords
# The 8 ways to flip / rotate a grid; exactly one should line up all the
# known lights with a single consistent translation.
orientations = [
  lambda x, y: (x, y),
  lambda x, y: (-y, x),
  lambda x, y: (-x, -y),
  lambda x, y: (y, -x),
  lambda x, y: (-x, y),
  lambda x, y: (x, -y),
  lambda x, y: (y, x),
  lambda x, y: (-y, -x),
]

real_coords = None
for f in orientations:
  offsets = set()
  for n, (tx, ty) in coords.items():
    fx, fy = f(*fake_coords[n])
    offsets.add((tx - fx, ty - fy))
  if len(offsets) == 1:
    ox, oy = offsets.pop()
    real_coords = {}
    for n, (x, y) in fake_coords.items():
      fx, fy = f(x, y)
      real_coords[n] = (fx + ox, fy + oy)
    break

assert all(real_coords[n] == coords[n] for n in coords)
print(2026, real_coords[2026])