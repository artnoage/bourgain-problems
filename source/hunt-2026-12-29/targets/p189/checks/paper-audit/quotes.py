import re
from pathlib import Path


def norm(s):
    s = s.replace('\u2019', "'").replace('\ufb01', 'fi').replace('\ufb02', 'fl').replace('\ufb00', 'ff').replace('\ufb03', 'ffi')
    s = re.sub(r'-\s*\n\s*', '', s)
    s = re.sub(r'[^A-Za-z0-9]+', '', s)
    return s.lower()


Q = [
    ('2502.02344v1', 'confident that this approach extends to a broader class of disordered systems'),
    ('2502.02344v1', 'numerical works consistently report that the wave packet spreads as a power law over time'),
    ('2502.02344v1', 'a clear tension'),
    ('gia25', 'Finding probabilistic estimates on linear combinations of Anderson eigenvalues is therefore crucial to proving slow spreading in the DNLS, but such estimates appear to be quite involved'),
    ('2308.10572v2', 'the state-of-the-art numerics may well be unable to capture the long-time behavior of such classical disordered systems'),
    ('0805.3520v1', 'would have needed precise information on how the eigenfunctions vary as the potential varies'),
    ('2612.26818v1', 'more challenging problem'),
    ('1007.1912v1', 'with a finite probability for a given initial condition with sufficiently small norm'),
    ('0805.4632v1', 'one of the central questions is whether'),
    ('0805.4632v1', 'remains localized for all'),
]
for f, q in Q:
    t = Path(f + '.txt').read_text(errors='replace')
    pages = t.split('\f')
    hit = [i + 1 for i, p in enumerate(pages) if norm(q) in norm(p)]
    whole = norm(q) in norm(t)
    print(f"{f}: {'FOUND' if whole else 'NOT FOUND'} on pdf page(s) {hit} :: {q[:90]}")
