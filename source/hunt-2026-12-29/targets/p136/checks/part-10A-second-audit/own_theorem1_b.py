"""Same test as own_theorem1.py with more nodes: narrow gap next to a wide band, and large gaps."""
import sys
import own_theorem1 as o
from mpmath import mpf, pi, cos
def nodes(n):
    o.NODES = n
    o.TH = [(2 * j - 1) * pi / (2 * n) for j in range(1, n + 1)]
    o.CO = [cos(t) for t in o.TH]
nodes(420)
o.test([2, 5], ["14", "0.5"], ["1", "1"])
nodes(260)
o.test([1, 2], ["19", "30"], ["1", "-1"])
o.test([1, 2, 3], ["18", "33", "38"], ["1", "0.2", "-0.6"])
