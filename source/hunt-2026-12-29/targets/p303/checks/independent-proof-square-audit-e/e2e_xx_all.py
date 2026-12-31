"""e2e.py (xx-block against tP_1) with COMPLETE lists of critical points as break points (Morse count checked at every t) (audit e)."""
import sys
import e2e_full_all      # replaces endtoend.criticals by the complete search
from e2e import run

if __name__ == "__main__":
    for nm in sys.argv[1].split(","):
        for sg in (1, -1):
            run(nm, sg, sys.argv[2].split(","))
