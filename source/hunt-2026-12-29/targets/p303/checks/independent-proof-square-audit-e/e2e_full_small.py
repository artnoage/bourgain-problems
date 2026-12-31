"""ff-block of the full end-to-end test at a ten times smaller t0 (audit e): is the relative difference 2e-2 of e2e_full.py at [EE+] an O(t|L|^c) effect?"""
import sys
from e2e_full import Fam, part1
if __name__ == "__main__":
    for nm in sys.argv[1].split(","):
        print("=====", nm)
        f = Fam(nm)
        part1(f, 1, sys.argv[2], nq=32, ns=int(sys.argv[3]))
