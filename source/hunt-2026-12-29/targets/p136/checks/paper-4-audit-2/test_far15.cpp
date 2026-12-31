// Step 6 of Section 50: the influence of the modes |k| < (1-theta)N on S . dV_3, S = D_j or Y_j.
// The modes of S (and all k >= (1-theta)N) are closed gaps here, so that S.dV_3 = 16 sum tau_a G_<(psi(pi N + 2 pi a)) exactly.
// (1) with the inverse function psi, (2) with the contour integral
//     (1/2 pi i) oint_{|z-pi N| = 0.7 pi theta N} G_<(z) w_<'(z) sum_a tau_a/(w_<(z)-pi N-2 pi a) dz,
// (3) the bound 16*(rad/dist)*sup|G_<|*sup|w_<'| (r+1)! 2^{r(r+1)/2} (2 pi/dist)^{r+1}  with dist = min |w_<(z)-x|,
// (4) the bound of the paper, Step 6: 16*(0.7/0.145)*1.5*sup_C|G_<| Xi_j with Xi_j containing 14/(theta n_0).
// Actions 15 kappa rho_j.
// usage: test_far j kappa blocks(=number of open low blocks, 0: all up to the cut)
#include "gaps.hpp"
typedef __complex128 Cq;

int main(int argc, char** argv) {
    int j = atoi(argv[1]); Q ka = strtoflt128(argv[2], nullptr); int lowb = atoi(argv[3]);
    Chain ch(j + 2);
    for (int t = 0; t < 2; t++) {
        Q N = 2 * (ch.s[j] + t * ch.be[j]) + 1;
        Q theta = 1 / (4 * ch.lam[j]);
        Q cut = (1 - theta) * N;
        std::vector<Q> n, I;
        int B = lowb ? lowb : j + 1;
        for (int b = 0; b < B && b <= j; b++) for (long i = ch.s[b]; i < ch.s[b + 1]; i++) {
            Q k = 2 * i + 1; if (k >= cut) break;
            n.push_back(k); I.push_back(15 * ka * ch.rho[b]);
        }
        Gaps g(n, I, 2); g.solve(1e-30Q);
        long be = ch.be[j]; int r = ch.r[j];
        Q S1 = 0, sup1 = 0;
        for (long a = 0; a < be; a++) { Q v = g.Gat(g.psi(PI * N + 2 * PI * a)); S1 += tauf(a) * v; sup1 = fmaxq(sup1, fabsq(v)); }
        // contour
        auto ev = [&](Cq z, Cq& G, Cq& w, Cq& w1) {
            G = 0; w = 0; w1 = 0;
            for (int k = 0; k < g.G; k++) for (int p = 0; p < g.M; p++) {
                Q wv = g.d2[k] * g.W[p], sg = g.s[k * g.M + p];
                Cq a = 1 / (sg - z), b = 1 / (-sg - z);
                G += wv * g.gh[k * g.M + p] * (a + b); w += wv * g.chi[k * g.M + p] * (a + b); w1 += wv * g.chi[k * g.M + p] * (a * a + b * b);
            }
            G /= PI; w = z + w / PI; w1 = 1 + w1 / PI;
        };
        int T = 720; Q rad = 0.7Q * PI * theta * N;
        std::vector<Cq> part(T); std::vector<Q> aG(T), aw(T), dist(T), q0(T);
#pragma omp parallel for schedule(dynamic, 4)
        for (int l = 0; l < T; l++) {
            Q ph = 2 * PI * (l + 0.5Q) / T; Cq e = cosq(ph) + 1.0iQ * sinq(ph), z = PI * N + rad * e, G, w, w1;
            ev(z, G, w, w1);
            Cq K = 0; Q di = 1e30Q;
            for (long a = 0; a < be; a++) { Cq y = w - PI * N - 2 * PI * a; K += (Q)tauf(a) / y; di = fminq(di, cabsq(y)); }
            part[l] = G * w1 * K * rad * e / (Q)T; aG[l] = cabsq(G); aw[l] = cabsq(w1); dist[l] = di; q0[l] = cabsq(w - z);
        }
        Cq S2 = 0; Q mG = 0, mw = 0, di = 1e30Q, mq = 0;
        for (int l = 0; l < T; l++) { S2 += part[l]; mG = fmaxq(mG, aG[l]); mw = fmaxq(mw, aw[l]); di = fminq(di, dist[l]); mq = fmaxq(mq, q0[l]); }
        Q fac = powq(2, (Q)(r * (r + 1)) / 2); for (int l = 2; l <= r + 1; l++) fac *= l;
        Q b3 = 16 * rad / di * mG * mw * fac * powq(2 * PI / di, r + 1);
        Q Xi = fac * powq(14 / (theta * N), r + 1), b4 = 16 * (0.7Q / 0.145Q) * 1.5Q * mG * Xi;
        printf("j=%3d %c open gaps %5d thN=%7.1f | S.dV3=%+.6e contour %+.6e (rel.diff %.1e) | bound(3) %.2e bound(4) %.2e | dist/(pi theta N)=%.3f max|q|=%.1e | S.dV3/(beta kappa^2 rho)=%.2e  sup|G|/kappa^2=%.1e Xi=%.1e rho=%.2f\n",
               j, t ? 'Y' : 'D', g.G, D_(theta * N), D_(16 * S1), D_(16 * crealq(S2)), D_(cabsq(S2 - S1) / fabsq(S1)), D_(b3), D_(b4), D_(di / (PI * theta * N)), D_(mq),
               D_(16 * S1 / (be * ka * ka * ch.rho[j])), D_(mG / (ka * ka)), D_(Xi), D_(ch.rho[j]));
    }
    return 0;
}
