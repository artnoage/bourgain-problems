"""Audit 3: whittaker_hill.py with more nodes in the quadrature of the action of the first two open gaps
(the first band is very thin for s = 1.5, so 70 Chebyshev nodes give only 10 digits of I_1)."""
import sys, runpy
import mathieu as ma
NQ1 = int(sys.argv.pop(3)) if len(sys.argv) > 3 else 200
old = ma.actions
def actions(a, E, nq=70):
    out = []
    for n in range(1, (len(E)+1)//2):
        k = NQ1 if n <= 2 else 70
        if E[2*n]-E[2*n-1] < 1e-5: k = 24
        out += old(a, [E[0], E[2*n-1], E[2*n]], k)
    return out
ma.actions = actions
print("nodes for the first two open gaps:", NQ1)
runpy.run_path("whittaker_hill.py", run_name="__main__")
