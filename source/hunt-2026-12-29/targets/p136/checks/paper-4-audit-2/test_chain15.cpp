// Size of D_j . dV_3 and Y_j . dV_3 for the chain of 49.1/49.2 (true vectors, beta_j = 64 for these j)
// usage: test_chain m kappa mode [M]
// mode 0: J = 6 rho_j + Delta(P), P = 0.7 v_N-like;  mode 1: P_k = +-1.04 rho_k (random signs);
// mode 2: J_n random in (0, 9 rho_j), not constant on the supports; mode 3: J_n = 9 rho_j or tiny, random
// modes 4-8: adversarial patterns, see below
#include "gaps.hpp"
#include <random>

int main(int argc, char** argv) {
    int m = atoi(argv[1]); Q ka = strtoflt128(argv[2], nullptr); int mode = atoi(argv[3]); int M = argc > 4 ? atoi(argv[4]) : 3;
    Chain ch(m + 3);
    std::mt19937_64 rng(1234 + mode);
    auto U = [&]() { return (Q)((rng() >> 11) * 0x1.0p-53); };
    std::vector<Q> n, I; std::vector<int> blk, typ; std::vector<int> tt;
    std::vector<std::vector<int>> idD(m + 2), idY(m + 2);
    std::vector<Q> th(m + 3); th[0] = 0.5Q; for (int j = 0; j + 1 < m + 3; j++) th[j + 1] = fminq(th[j], powq(2, -j) - th[j]);
    for (int j = 0; j <= m + 1; j++) {
        for (int t = 0; t < 2; t++) {
            if (t == 0 && j > m) continue;
            Q P = 0;
            if (mode == 0) P = 0.7Q * (t == 0 ? powq(2, -j) : th[j]);
            if (mode == 1) P = (rng() & 1 ? 1.04Q : -1.04Q) * ch.rho[j];
            for (long a = 0; a < ch.be[j]; a++) {
                long i = ch.s[j] + t * ch.be[j] + a;
                Q J = 6 * ch.rho[j] + 2 * tauf(a) * P;
                if (mode == 2) J = FAC * ch.rho[j] * (U() * 0.999Q + 0.001Q);
                if (mode == 3) J = FAC * ch.rho[j] * (rng() & 1 ? 1 : 1e-6Q);
                if (mode == 4) J = FAC * ch.rho[j] * (tauf(a) > 0 ? 1 : 1e-9Q);          // aligned with the signs of S
                if (mode == 5) J = FAC * ch.rho[j] * (tauf(a) < 0 ? 1 : 1e-9Q);          // anti-aligned
                if (mode == 6) J = FAC * ch.rho[j] * (a == 0 || a == ch.be[j] - 1 ? 1 : 1e-9Q);  // only the ends of each support
                if (mode == 7) J = FAC * ch.rho[j] * (a < ch.be[j] / 2 ? 1 : 1e-9Q);     // half of each support
                if (mode == 8) J = FAC * ch.rho[j];                                      // everything maximal
                (t == 0 ? idD : idY)[j].push_back(n.size());
                n.push_back(2 * i + 1); I.push_back(ka * J); tt.push_back(tauf(a));
            }
        }
        if (j == m) { n.push_back(2 * (ch.s[j] + 2 * ch.be[j]) + 1); I.push_back(ka * ch.rho[j] * ((mode == 3 || mode == 9) ? 15 : 1)); tt.push_back(0); }
    }
    Gaps g(n, I, M); g.solve(1e-26Q);
    Q mx = 0, mx2 = 0, fm = 0; int wj = -1; char wt = '?';
    std::vector<double> rows;
    for (int j = 0; j <= m + 1; j++) for (int t = 0; t < 2; t++) {
        auto& id = (t == 0 ? idD : idY)[j]; if (id.empty()) continue;
        Q S = 0; for (int i : id) S += 2 * tt[i] * g.freq[i];
        Q ra = fabsq(S) / (ch.be[j] * powq(ka, 1.5Q) * ch.rho[j]);
        if (ra > mx) { mx = ra; wj = j; wt = t ? 'Y' : 'D'; }
        mx2 = fmaxq(mx2, fabsq(S) / (ch.be[j] * ka * ka * ch.rho[j]));
        rows.push_back(D_(S / (ch.be[j] * ka * ka * ch.rho[j])));
    }
    for (int i = 0; i < g.G; i++) fm = fmaxq(fm, fabsq(g.freq[i]) / (ka * ka));
    printf("m=%2d kappa=%.0e mode %d gaps %4d it %d/%d | max |S.dV3|/(beta kappa^{3/2} rho) = %.3e (%c_%d) | max |S.dV3|/(beta kappa^2 rho) = %.4e | max |dV3/dI_n|/kappa^2 = %.3e\n",
           m, D_(ka), mode, g.G, g.it1, g.it2, D_(mx), wt, wj, D_(mx2), D_(fm));
    if (argc > 5) { printf("   S.dV3/(beta kappa^2 rho_j), order D_0,Y_0,D_1,Y_1,...:"); for (size_t i = 0; i < rows.size(); i++) printf(" %.2e", rows[i]); printf("\n"); }
    return 0;
}
