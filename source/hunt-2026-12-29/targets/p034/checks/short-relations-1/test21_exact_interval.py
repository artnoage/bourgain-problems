"""(2.1) by exact enumeration for A = {1,...,10} and A = {-5,...,5} minus 0 (very many short relations), as subsets of Z (realised in Z_4099)."""
import re, io, contextlib
src = open('test21_exact12.py').read().split("ths = [")[0]
exec(src)
ths = [0.02, 0.05, 0.1, 0.15, 0.2, 0.2123]
bad = 0
bad += run("Z, A = 1..10", [4099], [(j,) for j in range(1, 11)], [1, 2, 3, 4, 6], ths)
bad += run("Z, A = +-1..+-5", [4099], [((j) % 4099,) for j in range(-5, 6) if j], [1, 2, 3, 4, 6], ths)
print("violations in total:", bad)
