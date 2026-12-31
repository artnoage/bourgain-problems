"""End-to-end test of all blocks with COMPLETE lists of critical points (crit_all.py, Morse count checked at every t) (audit e)."""
import sys
import endtoend
from crit_all import allcrit, types


def crit2(w, extra, ngrid=None):
    from flint import acb_mat
    C = acb_mat(w.C)
    cr = allcrit(C, extra, 120)
    ty = types(C, cr)
    assert sum(x > 0 for x in ty) == sum(x < 0 for x in ty), "Morse count"
    return cr


endtoend.criticals = crit2
from e2e_full import Fam, part1

if __name__ == "__main__":
    for nm in sys.argv[1].split(","):
        for side in [int(x) for x in sys.argv[2].split(",")]:
            print("=====", nm, "(complete lists of critical points)")
            f = Fam(nm)
            part1(f, side, sys.argv[3], nq=32, ns=int(sys.argv[4]))
