from utils import *
from itertools import batched

D = [line.strip() for line in open("input")]

recurse = {}
mundane = {}
dists = {}
# pipe shape -> indexes into starts
dirs = {'-': (1,3), '|': (0,2), '7': (3,2), 'L': (0,1), 'J': (0,3), 'F': (1,2)}

for batch in batched(bundles(D),4):
  name = batch[0][0].split('"')[1]
  recurse[name] = batch[1]
  mundane[name] = batch[2]
  G,w,h,_ = grid_from_strs(batch[2])
  starts = ((w//2, 0), (w-1,h//2), (w//2,h-1), (0,h//2))
  def neighbors(p):
    for n in grid_neighbors(p, w):
      if G[n[1]][n[0]] == '.':
        yield n

  dists[name] = {}
  for d,(a,b) in dirs.items():
    r = dynamic_find_shortest_path(neighbors, starts[a], starts[b])
    # path length counts cells, we want steps
    dists[name][d] = r - 1 if r != None else None


# By inspection, the way the rooms are arranged each block is only open
# middle of each side (this was a guess that they would be like the zoomed in ones)
for level in range(9):
  ndists = {}
  for name, R in recurse.items():
    w,h = len(R[0]), len(R)
    graph = defaultdict(list)
    for y in range(h):
      for x in range(w):
        # through the room
        for d,(a,b) in dirs.items():
          c = dists[R[y][x]][d]
          if c != None:
            graph[(x,y,a)].append((c, (x,y,b)))
            graph[(x,y,b)].append((c, (x,y,a)))
        # through the doors to the rooms east and south
        if x+1 < w:
          graph[(x,y,1)].append((1, (x+1,y,3)))
          graph[(x+1,y,3)].append((1, (x,y,1)))
        if y+1 < h:
          graph[(x,y,2)].append((1, (x,y+1,0)))
          graph[(x,y+1,0)].append((1, (x,y,2)))

    starts = ((w//2,0,0), (w-1,h//2,1), (w//2,h-1,2), (0,h//2,3))
    ndists[name] = {}
    for d,(a,b) in dirs.items():
      c,_ = dijkstra(graph, starts[a], starts[b])
      ndists[name][d] = c if c != math.inf else None
  dists = ndists
  print(level, dists['T'])

print(dists['T']['-'])
