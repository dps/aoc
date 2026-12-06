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
corners = set()
edges = set()
top_edge = set()
for n in G:
  if len(G[n]) == 2:
    corners.add(n)
  if len(G[n]) == 3:
    edges.add(n)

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
  global corners, edges, visited, top_edge, fake_coords, rev_coords
  print("outer_ring", ox, oy, top_left)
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
  print(nxt)
  fake_coords[nxt] = (ox+1, oy+1)
  rev_coords[(ox+1, oy+1)] = nxt
  return nxt, (ox+1, oy+1)


px, py = 0,0
s = next(iter(corners))
ntl, np = outer_ring(0,0,s)

while ntl != center:
  for n in visited:
    del(G[n])
    for g in G:
      G[g] -= {n}

  corners = set()
  edges = set()
  visited = set()
  for n in G:
    if len(G[n]) == 2:
      corners.add(n)
    if len(G[n]) == 3:
      edges.add(n)
  print(ntl)
  ntl, np = outer_ring(np[0], np[1], ntl)

print(len(fake_coords))

print(fake_coords.keys() - graph.keys())

print(fake_coords[1])
print(fake_coords[2])
print(fake_coords[3])

coords = {
  1: (47, 30),
  2: (29, 59),
  3: (56, 35),
}  # {1: (11,20), 2:(10,22), 3:(12,20)} #{1: (47,30), 2:(29,59), 3:(56,35)}

# Need to find a rotation / translation to map onto fake coords
# The 8 ways to flip / rotate a grid; exactly one should line up all the
# known lights with a single consistent translation.
orientations = {
  "identity": lambda x, y: (x, y),
  "rot90": lambda x, y: (-y, x),
  "rot180": lambda x, y: (-x, -y),
  "rot270": lambda x, y: (y, -x),
  "flip x": lambda x, y: (-x, y),
  "flip y": lambda x, y: (x, -y),
  "transpose": lambda x, y: (y, x),
  "anti-transpose": lambda x, y: (-y, -x),
}

real_coords = None
for name, f in orientations.items():
  offsets = set()
  for n, (tx, ty) in coords.items():
    fx, fy = f(*fake_coords[n])
    offsets.add((tx - fx, ty - fy))
  if len(offsets) == 1:
    ox, oy = offsets.pop()
    print("orientation", name, "offset", (ox, oy))
    real_coords = {}
    for n, (x, y) in fake_coords.items():
      fx, fy = f(x, y)
      real_coords[n] = (fx + ox, fy + oy)
    break

assert all(real_coords[n] == coords[n] for n in coords)
print(2026, real_coords[2026])