from utils import *
from math import isqrt

D = [line.strip() for line in open("input")]

seed = D[0].split(": ")[1]
password = seed
start = ints(D[1])[0]
length = ints(D[2])[0]

i=0
while len(password) < start + length:
  frag = password[i:i+i+1]
  password = password + str("".join(reversed(frag)))
  i+=1

print(password[start-1:start+length-1])


# 01234567 8 9 101112131415161718192021222324
# qkbfmvhp 0 2 1 5 4 3 9 8 7 6 14 13 12 11 10
# ^^^ len(str)
# Triangular numbers:
# 1 + 2 + 3 + ... + n = n(n+1)/2 = T(n)

def char_at(seed, p):
  L = len(seed)
  while p >= L:
    q = p - L
    m = (isqrt(8 * q + 1) - 1) // 2
    k = q - m * (m + 1) // 2
    p = 2 * m - k
  return seed[p]

for i in range(100000000000000 + start, 100000000000000 + start + length):
  print(char_at(seed, i-1), end="")
print()