"""Referee: R(r1) < 10^-10 for all alpha in [alpha_-, alpha_+] (needed for kappa > 1 - 10^-20), in both programs."""
import json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, "current")
from flint import arb, fmpq
import verify_vortex_arb as A
import verify_vortex_int as I
for s in json.load(open("current/certificate_vortex.json"))["states"]:
    m, n, r1 = s["m"], int(s["n"]), s["r1"]
    u, v, M = A.to_r1(m, arb(fmpq(n, 10**50)).union(arb(fmpq(n+1, 10**50))), r1)
    U = I.integrate(m, n, 1, r1, "A")[0]
    print(f"m = {m}: program 1: R({r1}) < 1e-10: {u < arb(fmpq(1, 10**10))} (R = {u.str(6, radius=False)});  program 2: {U*10**10 < I.ONE} (U = {U/I.ONE:.6e})")
