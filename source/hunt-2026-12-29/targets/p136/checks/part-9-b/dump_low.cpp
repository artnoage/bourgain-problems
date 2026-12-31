// writes the finite gap data (nodes, weights*chi, weights*Gamma) of the first B blocks with actions 9 kappa rho_j
#include "gaps.hpp"
int main(int argc, char** argv) {
    int B = atoi(argv[1]); Q ka = strtoflt128(argv[2], nullptr);
    Chain ch(B + 1);
    std::vector<Q> n, I;
    for (int b = 0; b < B; b++) for (long i = ch.s[b]; i < ch.s[b + 1]; i++) { n.push_back(2 * i + 1); I.push_back(9 * ka * ch.rho[b]); }
    Gaps g(n, I, 4); g.solve(1e-31Q);
    char b1[64], b2[64], b3[64];
    for (int k = 0; k < g.G; k++) for (int p = 0; p < g.M; p++) {
        Q w = g.d2[k] * g.W[p] / PI;
        quadmath_snprintf(b1, 64, "%.34Qe", g.s[k * g.M + p]);
        quadmath_snprintf(b2, 64, "%.34Qe", w * g.chi[k * g.M + p]);
        quadmath_snprintf(b3, 64, "%.34Qe", w * g.gh[k * g.M + p]);
        printf("%s %s %s\n", b1, b2, b3);
    }
    return 0;
}
