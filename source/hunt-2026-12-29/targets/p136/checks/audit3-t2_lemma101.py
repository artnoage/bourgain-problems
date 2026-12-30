"""Independent enumeration for Lemma 10.1 and the claim in 9B.
For all (n,m) in Z_j with Omega=0 and entries of modulus <= B: let Nmax = max{|l| : k_l != 0} - 1 (the largest
integer N for which k is 'high').  Check  mu_2 >= Nmax/(2r), mu_3 >= sqrt(Nmax)/r with r=j (worst case r>=j),
and for j=3 the sharper mu_3 >= sqrt(Nmax)/2 of 9B.   All comparisons in integers."""
import itertools, collections, sys

def run(j, B):
    groups = collections.defaultdict(list)
    for t in itertools.combinations_with_replacement(range(-B, B + 1), j):
        groups[(sum(t), sum(a * a for a in t))].append(t)
    npairs = 0; viol = 0; best3 = None; best2 = None; viol9b = 0
    for key, L in groups.items():
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                n, m = L[a], L[b]
                cn, cm = collections.Counter(n), collections.Counter(m)
                supp = [abs(l) for l in set(n) | set(m) if cn[l] != cm[l]]
                if not supp: continue
                npairs += 1
                N = max(supp) - 1
                if N < 1: continue
                mu = sorted((abs(x) for x in n + m), reverse=True)
                r = j
                if not (2 * r * mu[1] >= N): viol += 1
                if not (r * r * mu[2] ** 2 >= N): viol += 1
                if j == 3 and not (4 * mu[2] ** 2 >= N): viol9b += 1
                q3 = mu[2] ** 2 / N
                q2 = mu[1] / N
                if best3 is None or q3 < best3[0]: best3 = (q3, n, m)
                if best2 is None or q2 < best2[0]: best2 = (q2, n, m)
    print(f"j={j} B={B}: resonant pairs {npairs}, violations {viol}" + (f", 9B violations {viol9b}" if j == 3 else ""))
    print("   min mu_3^2/N =", best3, " (claimed >= 1/r^2 =", 1 / j ** 2, ")")
    print("   min mu_2/N =", best2, " (claimed >= 1/(2r) =", 1 / (2 * j), ")")

run(3, 40)
run(4, 14)
run(5, 7)
