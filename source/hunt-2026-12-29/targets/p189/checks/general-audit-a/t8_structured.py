r"""Attempt to break Lemma 5 with structured potentials (point (e) of Section 3 of the audit): runs t5_lemma5_full.py with another potential.
Usage: python3 t8_structured.py D R d B seed m digits KIND
KIND: sym (V(-x)=V(x)+small), blocks (identical blocks of length 7 + small), plateau (runs of 3 equal sites between random sites + small),
      twolevel (values +-B/2 + small)"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 't5_lemma5_full.py')).read()
kind = sys.argv[8]
gen = {
'sym': """
V = {}
for x in box:
    mx = tuple(-c for c in x)
    V[x] = V[mx] + 1e-2 * rng.uniform(-1, 1) if mx in V else rng.uniform(-B + 0.01, B - 0.01)
""",
'blocks': """
pat = {}
V = {}
for x in box:
    key = tuple(c % 7 for c in x)
    if key not in pat: pat[key] = rng.uniform(-B + 0.05, B - 0.05)
    V[x] = pat[key] + 5e-2 * rng.uniform(-1, 1)
""",
'plateau': """
V = {}
for x in box:
    key = x[0] % 5
    V[x] = (rng.uniform(-B, B) if key >= 3 else 0.02 * rng.uniform(-1, 1))
""",
'twolevel': """
V = {x: rng.choice([-1, 1]) * B / 2 + 0.3 * rng.uniform(-1, 1) for x in box}
""",
}[kind]
line = "V = {x: rng.uniform(-B, B) for x in box}\n"
assert line in src
src = src.replace(line, gen)
print("KIND", kind)
exec(compile(src, 't5_structured', 'exec'))
