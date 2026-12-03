import sys
import os
sys.path.append(os.path.abspath("../lib/py-common"))
import helpers as hlp

inputs = hlp.get_file_content_as_lines("../inputs/day-01.txt", int)
counts = {k:0 for k in set(inputs)}
for e in inputs:
  counts[e] += 1

l = sorted([(k, c) for (k, c) in counts.items()], key = lambda kc : kc[1])
a, b, c = tuple(l[-3:])
print(a, b, c)
p1 = a[0] * b[0] * c[0]
print(p1)

a, b, c = tuple(l[:3])
print(a, b, c)
p2 = a[0] * b[0] * c[0]
print(p2)