import numpy as np, sys
src = open('simulate.py').read(); src = src[:src.index("g = (np.sqrt(5)")]
sys.argv = ['x', '5']
exec(src)
for eps in (0.004, -0.004):
    for M, A in ((9.0, 0.01), (9.0, 0.001), (8.2, 0.01)):
        run(2, 5, [np.sqrt(2) - 1, np.sqrt(3) - 1], eps, M, A, 1500, 0.02)
