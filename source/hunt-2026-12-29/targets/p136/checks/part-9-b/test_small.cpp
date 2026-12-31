// Tests of the solver and of the formulas used in Section 50, small sets of open gaps.
#include "gaps.hpp"
#include <cstdlib>

int main() {
    printf("A. (44.5): dV_3/dI_n = 8(r_n + 3/4 I_n) against central differences of V_3 = 3 sum I^2 - 16 sum n int v^3 dlambda\n");
    {
        std::vector<Q> n = {1, 3, 5, 7, 12}, I = {0.013Q, 0.02Q, 0.007Q, 0.011Q, 0.005Q};
        Gaps g(n, I, 14); g.solve();
        printf("   iterations %d, %d\n", g.it1, g.it2);
        for (int i = 0; i < (int)n.size(); i++) {
            Q h = 1e-6Q; Q v[4];
            int c = 0;
            for (int sgn : {-2, -1, 1, 2}) { auto J = I; J[i] += sgn * h; Gaps gg(n, J, 14); gg.solve(); v[c++] = gg.V3(); }
            Q der = (v[0] - 8 * v[1] + 8 * v[2] - v[3]) / (12 * h);
            printf("   n=%2.0f  formula % .20e  difference quotient % .20e  rel. diff %.1e\n", D_(n[i]), D_(g.freq[i]), D_(der), D_(fabsq(der / g.freq[i] - 1)));
        }
    }
    printf("B. closed gap as limit: a gap with tiny action has dV_3/dI_n = 8 G(psi(pi n)), w(psi(x)) = x\n");
    {
        std::vector<Q> n0 = {1, 3, 5}, I0 = {0.01Q, 0.02Q, 0.015Q};
        Gaps g0(n0, I0, 14); g0.solve();
        for (int N : {7, 9, 21}) {
            for (Q eta : {(Q)1e-6Q, (Q)1e-12Q, (Q)1e-18Q}) {
                auto n = n0; auto I = I0; n.push_back(N); I.push_back(eta);
                Gaps g(n, I, 14); g.solve();
                Q lim = 8 * g0.Gat(g0.psi(PI * N));
                printf("   n=%2d I_n=%.0e: % .20e  limit % .20e  diff %.2e\n", N, D_(eta), D_(g.freq[3]), D_(lim), D_(g.freq[3] - lim));
            }
        }
    }
    printf("C. (50.2): r_n + 3/4 I_n - <G_(n)>_n, divided by kappa^{1/2} I_n and by kappa I_n;  E = 1,3,...,39, I_n = kappa/(1+n/8)^3*(random)\n");
    for (Q ka : {(Q)1e-1Q, (Q)1e-2Q, (Q)1e-3Q, (Q)1e-4Q, (Q)1e-5Q}) {
        std::vector<Q> n, I; srand(5);
        for (int k = 1; k < 40; k += 2) { n.push_back(k); I.push_back(ka / powq(1 + k / (Q)8, 3) * (1 + rand() % 100) / 50); }
        Gaps g(n, I, 8); g.solve();
        Q a = 0, b = 0;
        for (int i = 0; i < g.G; i++) { a = fmaxq(a, fabsq(g.bracket[i]) / (sqrtq(ka) * I[i])); b = fmaxq(b, fabsq(g.bracket[i]) / (ka * I[i])); }
        printf("   kappa=%.0e  max |..|/(kappa^{1/2} I_n) = %.4e   max |..|/(kappa I_n) = %.4e\n", D_(ka), D_(a), D_(b));
    }
    printf("D. (44.26) and (44.28): J_2 from the expansion (44.27) of w; E = 1,3,...,39, same actions\n");
    for (Q ka : {(Q)1e-1Q, (Q)1e-2Q, (Q)1e-3Q, (Q)1e-4Q, (Q)1e-5Q}) {
        std::vector<Q> n, I; srand(5);
        for (int k = 1; k < 40; k += 2) { n.push_back(k); I.push_back(ka / powq(1 + k / (Q)8, 3) * (1 + rand() % 100) / 50); }
        Gaps g(n, I, 10); g.solve();
        Q u2, H, J2; invariants(g, u2, H, J2);
        Q a = 0, e = 0, f = 0, hk = 0, par = 0;
        for (int i = 0; i < g.G; i++) {
            Q v3 = g.vpow(i, 3), v5 = g.vpow(i, 5);
            a += powq(2 * PI * n[i], 5) * I[i];
            e += n[i] * n[i] * I[i] * I[i];
            f += -(Q)640 / 3 * PI * PI * powq(n[i], 3) * v3 + 64 * n[i] * v5;
            hk += powq(2 * PI * n[i], 3) * I[i] - 16 * n[i] * v3;
            par += 2 * (2 * PI * n[i]) * I[i];
        }
        Q ex = a + 2.5Q * u2 * u2 + f, ap = a + 2.5Q * u2 * u2 - 40 * PI * PI * e;
        printf("   kappa=%.0e  Parseval int u^2/(2 sum 2 pi n I_n) - 1 = %.1e  H/H_K - 1 = %.1e  (44.28) rel %.1e   [J_2 - (44.26)]/kappa^{5/2} = % .4e  /kappa^3 = % .4e\n",
               D_(ka), D_(u2 / par - 1), D_(H / hk - 1), D_(ex / J2 - 1), D_((J2 - ap) / powq(ka, 2.5Q)), D_((J2 - ap) / powq(ka, 3)));
    }
    return 0;
}
