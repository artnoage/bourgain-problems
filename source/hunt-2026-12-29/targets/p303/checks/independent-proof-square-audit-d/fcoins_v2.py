"""Table of 8.5 with exactly the normalisation that version 2 states (vectors u_1,u_2, basis of U^perp, row scalings).
   The computation is that of fcoins.py (resolvent, periods); only the vectors and the scalings are replaced.  High precision, not certified."""
import sys
names = sys.argv[1:]; sys.argv = ['fcoins.py']
src = open('fcoins.py').read().split('if __name__ == "__main__":')[0]
def rep(a, b):
    global src
    assert src.count(a) == 1, a; src = src.replace(a, b)
rep("u1 = M_([1, 1, 1, 1]); acot", "u1 = M_([half]*4); acot")
rep("Kt = mp.diag([X0, -X0, v0, -v0]); u2 = Kt*et + I*et", "u2 = U2[name]")
rep("assert mp.norm((mp.eye(4) - C)*u2 - 2*I*bv) < 1e-60", "assert mp.norm((mp.eye(4) - C)*u2 - 2*I*bv) < 1e-60 and mp.norm(u2 - U2[name]) < 1e-60")
rep("    res.update(F1=", """    def F2v2(Ph): return isof(minors_vec([[x/(abs(Ph[k_][0, 0]) + abs(Ph[k_][1, 1]) + abs(Ph[k_][0, 1])) for x in isorow(Ph[k_])] for k_ in (3, 4, 5)]))
    cc = abs(Kb[0][0, 0]) + abs(Kb[0][1, 1]) + abs(Kb[0][0, 1])
    F5v2 = isof(minors_vec([[x/cc**n for x in isorow(Kb[n-1]) + [-mp.re(det[n])]] for n in range(1, 5)]))
    F4v2 = F4/2 if caseII else F4               # [C+-]: for F_4 u_1=(1,1,1,1); the coefficient of u_1 is halved
    res['V2'] = [F1.real, F1.imag, F2v2(Phi), F2v2(Phi21), F3, F4v2.real, F4v2.imag, F5v2, F6]
    res.update(F1=""")
exec(src)
def G(g, v): return M_([g*x for x in v])
uA = [1-3*I, 1+3*I, -Q(14, 9)+2*I, -Q(14, 9)-2*I]; uB = [1+3*I, 1-3*I, (9-12*I)/5, mp.mpf(-3)]; uC = [Q(5, 4), -Q(3, 4)-I, Q(1, 3)+I, Q(1, 3)-I]
U2 = {"SS+": G(Q(13, 8), uA), "SS-": G(Q(29, 8), uA), "EE+": G(-Q(24, 25), uA), "EE-": G(Q(8, 5), uA), "B>": G(Q(718, 245), uB), "B<": G(-Q(18, 5), uB), "C+": G(1, uC), "C-": G(1, uC)}
# printed table, version 2: Re F1, Im F1, F2(12), F2(21), F3, Re F4, Im F4, F5, F6
TABLE = {"SS+": "0.01601 -0.0000207 -0.0020979 -0.00059316 -0.003183 -0.9536 0 1.3073e-5 -150.6",
         "SS-": "0.005649 0.000573 0.00017130 -9.7654e-5 -0.0001005 -0.4163 0 -1.16890 -1.072",
         "EE+": "-0.03189 0.01392 0.0054564 0.042186 -0.0001661 0.02658 0 6.6190e10 -13.89",
         "EE-": "0.04248 -0.000796 -0.072361 -0.0019819 -0.008783 0.8213 0 946.82 -3781",
         "B>": "-0.003111 0.01083 0.00029757 0.00018694 -0.004834 0.2296 0 1.98843e-4 -18.49",
         "B<": "0.002532 -0.008814 -0.0041380 -0.00014743 -0.004834 -0.6360 0 2.2056 -18.49",
         "C+": "-0.13696 0.11648 -0.0079916 -0.0022681 -3.296e-5 5.526 -1.539 -7.536e-5 2.795e-5",
         "C-": "-0.12961 0.11581 -0.0012739 -0.011389 -1.397e-4 2.394 -5.284 0.009631 6.232e-6"}
def unit(s):                                   # one unit of the last printed digit
    m, e = (s.lower().split('e') + ['0'])[:2]; d = len(m.split('.')[1]) if '.' in m else 0; return mp.mpf(10)**(int(e) - d)
if __name__ == "__main__":
    lab = ["Re F1", "Im F1", "F2(12)", "F2(21)", "F3", "Re F4", "Im F4", "F5", "F6"]; bad = 0
    names = names or list(COINS)
    with Pool(min(8, len(names))) as p:
        for name, r in p.imap(run, names):
            print("[%s]" % name)
            for l, x, s in zip(lab, r['V2'], TABLE[name].split()):
                ok = abs(x) < 1e-60 if s == '0' else abs(x - mp.mpf(s)) <= unit(s); bad += not ok
                print("   %-7s %-16s printed %-12s %s" % (l, mp.nstr(x, 8), s, "agrees" if ok else "DIFFERS"))
            sys.stdout.flush()
    print("entries that differ by more than one unit of the last printed digit:", bad)
