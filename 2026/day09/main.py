from utils import *

D = [line.strip() for line in open("input")]

print(D)

G,w,h,_ = grid_from_strs(D)

G[0][0] = 'F'
print(G)

while True:
  print_grid(G)
  print("*")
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

total = 0
base = {'|':2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.':0, '#':0}
for R in range(h):
  for C in range(w):
    total += base[G[R][C]] * (1 + R + 1000 * C)

print(total)
