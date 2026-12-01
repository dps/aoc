from utils import *

D = [int(line.strip()) for line in open("input")]

c = Counter(D)
print(reduce(lambda x,y:x*y, (map(lambda x:x[0], c.most_common(3)))))
print(reduce(lambda x,y:x*y, (map(lambda x:x[0], list(c.most_common())[-3:]))))