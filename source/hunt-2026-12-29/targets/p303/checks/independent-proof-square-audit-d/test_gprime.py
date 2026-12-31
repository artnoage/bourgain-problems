"""Version 2, Lemma 7.2: 'G'=G+tG_1+o(|t|)'.  Exact divided difference of the Schur complement S in delta,
   G'_exact = -(S(delta_a)-S(delta_b))/(delta_a-delta_b),  |delta| of the allowed size |t||L|^-3+|t|^2, against G+tG_1, block by block.
   usage: test_gprime.py seed"""
import sys
src = open('test_lemma72.py').read()
exec(src.split('if __name__ == "__main__":')[0])
for case in (1, 2):
    for g, dims in ((2, (1, 1)), (2, (2, 0)), (3, (1, 0)), (3, (0, 1))):
        D = make(case)
        xi = mat(2, 1); xi = xi/mp.sqrt((xi.H*xi)[0]).real
        Z0 = emb(herm(2), X, X); b = mat(2, 2); Z0 += emb(b, X, F) + emb(b.H, F, X) + emb(herm(2), F, F)
        rho, _ = constants(D, g, xi=xi, dims=dims, Z0=Z0, Y3extra=herm(4))
        B = basis(g, xi); Ga, Gb = spaces(D, rho, B)
        H = Ga if Gb is None else (Gb if Ga is None else mp.matrix([[Ga[i, 0], Gb[i, 0]] for i in range(4)]))
        Gg, G1g = B.H*D.G*B, B.H*D.G1*B
        n = B.cols; xs = [0] if g == 3 else []; fs = [n-2, n-1]
        print("case %d g=%d dims(a,b)=%s" % (case, g, dims))
        regs = [("|L|=|t|^-1/8", [Lpower(mp.mpf(1)/8, x) for x in (-40, -60, -80)]), ("tL^2=1", [solveL(mp.mpf(1)/2, mp.mpf(1), k) for k in (10**3, 10**5, 10**7)]),
                ("tL=.05", [solveL(1, mp.mpf('.05'), k) for k in (10**3, 10**5, 10**7)])]
        if case == 2: regs.append(("t^2L=.05", [solveL(2, mp.mpf('.05'), k) for k in (10**3, 10**5, 10**7)]))
        for name, Ls in regs:
            out = {'ff/|t|^2': [], 'xf/(|t||L|^-3+|t|^2)': [], 'xx/(|L|^-6+|t||L|^-3+|t|^2)': [], 'xx*|delta|/(|t||L|^-6+|t|^2|L|^-3+|t|^3)': []}
            for L in Ls:
                t = mp.e**L; at, aL = abs(t), abs(L); s = at/aL**3 + at**2
                da, db = mp.mpc(0.6, 0.35)*s, mp.mpc(-0.4, 0.2)*s
                S = [schurS(Rmat(D, L, rho) - (r0 + r1*t + de)*Gmat(D, L), B, H) for de in (da, db)]
                E = -(S[0] - S[1])/(da - db) - Gg - t*G1g
                out['ff/|t|^2'].append(max(abs(E[i, j]) for i in fs for j in fs)/at**2)
                if xs:
                    out['xf/(|t||L|^-3+|t|^2)'].append(max(max(abs(E[0, j]), abs(E[j, 0])) for j in fs)/(at/aL**3 + at**2))
                    out['xx/(|L|^-6+|t||L|^-3+|t|^2)'].append(abs(E[0, 0])/(aL**-6 + at/aL**3 + at**2))
                    out['xx*|delta|/(|t||L|^-6+|t|^2|L|^-3+|t|^3)'].append(abs(E[0, 0])*abs(da)/(at/aL**6 + at**2/aL**3 + at**3))
            print("   %-13s " % name + "; ".join("%s: %s" % (k, ' '.join(fmt(v) for v in vs)) for k, vs in out.items() if vs))
