from utils import *

D = [line.strip() for line in open("input")]

seed = D[0].split(": ")[1]
start = ints(D[1])[0]
length = ints(D[2])[0]
print(seed, start, length)

i=0
while len(seed) < start + length:
  frag = seed[i:i+i+1]
  seed = seed + str("".join(reversed(frag)))
  print(seed)
  i+=1

print(seed[start-1:start+length-1])
#assert(seed[start-1:start+length-1] == "dceacbed")