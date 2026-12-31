// (g): three open gaps n = 1, 3, 5 (actions 15 kappa each); all other gaps closed.
// S . dV_3 for S = D_j, Y_j (supports are closed gaps): dV_3/dI_n = 8 G(c_n), w(c_n) = pi n.
// Compared with the bound of Prop. 4.5, beta_j kappa^{3/2} rho_j, and with the crude size (no cancellation).
#include "gaps.hpp"
int main(int argc, char** argv) {
    Q ka = strtoflt128(argv[1], nullptr);
    Chain ch(130);
    std::vector<Q> n = {1, 3, 5}, I = {15 * ka, 15 * ka, 15 * ka};
    Gaps g(n, I, 8); g.solve(1e-32Q);
    for (int j : {1, 2, 3, 4, 6, 10, 20, 40, 100}) for (int t = 0; t < 2; t++) {
        Q S = 0, A = 0;
        for (long a = 0; a < ch.be[j]; a++) {
            Q nn = 2 * (ch.s[j] + t * ch.be[j] + a) + 1, v = 8 * g.Gat(g.psi(PI * nn));
            S += 2 * tauf(a) * v; A += 2 * fabsq(v);
        }
        Q b = ch.be[j] * powq(ka, 1.5Q) * ch.rho[j];
        printf("kappa=%.0e j=%3d %c: S.dV_3 = %+.3e, without cancellation %.3e, bound beta kappa^{3/2} rho = %.3e, quotient %.2e (without cancellation %.2e)\n",
               D_(ka), j, t ? 'Y' : 'D', D_(S), D_(A), D_(b), D_(fabsq(S) / b), D_(A / b));
    }
}
