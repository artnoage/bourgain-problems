// 51.5: change of J_2 between P_0 = mu_0 v_0 and P_N = mu_N v_N (c_k = 1 for these j), with mu = 1/|v|,
// computed from the expansion (44.27) of the quasi-momentum of the finite gap potential, against
// -160 pi^2 kappa^2 [ sum N(S_k) P_k^2 ].   usage: test_J2 m kappa [M]
#include "gaps.hpp"

int main(int argc, char** argv) {
    int m = atoi(argv[1]); Q ka = strtoflt128(argv[2], nullptr); int M = argc > 3 ? atoi(argv[3]) : 4;
    Chain ch(m + 3);
    Q J2[2], br[2], ap[2], par[2]; Q v0 = 0;
    for (int j = 0; j <= m; j++) v0 += powq(4, -j);
    Q rhob = ch.rho[m] / 2;
    for (int e = 0; e < 2; e++) {
        Q mu = 1 / sqrtq(v0 + (e ? 0.5Q : 0));
        std::vector<Q> n, I; br[e] = 0;
        for (int j = 0; j <= m + 1; j++) {
            for (int t = 0; t < 2; t++) {
                if (t == 0 && j > m) continue;
                Q P = t == 0 ? mu * powq(2, -j) : (e && j <= 1 ? mu / 2 : 0);
                for (long a = 0; a < ch.be[j]; a++) {
                    Q k = 2 * (ch.s[j] + t * ch.be[j] + a) + 1;
                    n.push_back(k); I.push_back(ka * (6 * ch.rho[j] + 2 * tauf(a) * P));
                    br[e] += k * k * P * P;
                }
            }
            if (j == m) { n.push_back(2 * (ch.s[j] + 2 * ch.be[j]) + 1); I.push_back(ka * rhob); }
        }
        Gaps g(n, I, M); g.solve(1e-31Q);
        Q u2, H; invariants(g, u2, H, J2[e]);
        Q a = 0, b = 0, p2 = 0;
        for (int i = 0; i < g.G; i++) { a += powq(2 * PI * n[i], 5) * I[i]; b += n[i] * n[i] * I[i] * I[i]; p2 += 4 * PI * n[i] * I[i]; }
        ap[e] = a + 2.5Q * u2 * u2 - 40 * PI * PI * b; par[e] = u2 / p2 - 1;
    }
    Q dj = J2[1] - J2[0], lead = -160 * PI * PI * ka * ka * (br[1] - br[0]);
    printf("m=%2d kappa=%.0e: J_2(P_N)-J_2(P_0) = %+.8e  formula %+.8e  quotient-1 = %+.2e  bracket = %.6e  [J_2-(44.26)]/kappa^{5/2} = %.3e  /kappa^3 = %.6e  Parseval %.0e\n",
           m, D_(ka), D_(dj), D_(lead), D_(dj / lead - 1), D_(br[1] - br[0]), D_((J2[0] - ap[0]) / powq(ka, 2.5Q)), D_((J2[0] - ap[0]) / powq(ka, 3)), D_(par[0]));
    return 0;
}
