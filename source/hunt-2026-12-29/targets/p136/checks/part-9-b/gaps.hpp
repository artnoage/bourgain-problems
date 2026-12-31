// Finite gap data of KdV from given actions, by the integral equations of Section 44 (Part 8).
// Audit of Part 9, auditor 2.  Quadruple precision (__float128), OpenMP.
//
// Unknowns: midpoints c_n, half lengths d_n, and chi_n = v/varrho_n at the M nodes
//   s = c_n + d_n x_q,  x_q = cos(q pi/(M+1)),  int_{g_n} v f ds = d_n^2 sum_q w_q chi_n(x_q) f(s_q).
// (44.8)  c_n = pi n - <W_(n)>_n,
// (44.9)  chi_n(t) = 1 + (1/pi) sum_{k != n} int_{g_k} v(sigma) H_n(sigma)/(sigma - t) dsigma,
//         H_n(sigma) = <1/(sigma - s)>_n = sgn(sigma-c_n)/sqrt((sigma-c_n)^2-d_n^2),
// (W3)    I_n = (4/pi) int v s ds.
// Gamma = varrho_n ghat_n:   ghat = b + K ghat with the same operator K as in (44.9) and
//         b_n(t) = -3 pi n < (v^2(s)-v^2(t))/(s-t) >_n      (Lemma 44.2 applied to (44.4)).
// Frequencies: dV_3/dI_n = 8 ( <G_(n)>_n + (3/pi) int v (s - pi n chi_n) ds )   (44.5),(44.10),(44.12).
#pragma once
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <algorithm>
#include <functional>
typedef __float128 Q;
static const Q PI = M_PIq;
static inline double D_(Q x) { return (double)x; }

struct Gaps {
    int G, M;
    std::vector<Q> n, I;            // modes, actions
    std::vector<Q> c, d, d2;        // midpoints, half lengths
    std::vector<Q> chi, gh, s;      // G*M
    std::vector<Q> X, W;            // nodes, weights
    std::vector<Q> Gmean, freq, bracket;
    int it1 = 0, it2 = 0;

    Gaps(const std::vector<Q>& n_, const std::vector<Q>& I_, int M_) : G(n_.size()), M(M_), n(n_), I(I_) {
        for (int q = 1; q <= M; q++) {
            X.push_back(cosq(q * PI / (M + 1)));
            Q si = sinq(q * PI / (M + 1));
            W.push_back(PI / (M + 1) * si * si);
        }
        c.resize(G); d.resize(G); d2.resize(G);
        chi.assign(G * M, 1); gh.assign(G * M, 0); s.assign(G * M, 0);
        for (int i = 0; i < G; i++) { c[i] = PI * n[i]; d2[i] = I[i] / (2 * PI * n[i]); d[i] = sqrtq(d2[i]); }
        setnodes();
    }
    void setnodes() {
        for (int i = 0; i < G; i++) for (int q = 0; q < M; q++) s[i * M + q] = c[i] + d[i] * X[q];
    }
    // (1/pi) sum_{k != n, k in +-E} int_{g_k} rho(sigma) H_n(sigma) [1, 1/(sigma-t_q)] dsigma,  rho = varrho f, f even
    void apply(int i, const std::vector<Q>& f, Q& mean, Q* out) const {
        mean = 0;
        for (int q = 0; q < M; q++) out[q] = 0;
        for (int k = 0; k < G; k++) {
            for (int p = 0; p < M; p++) {
                Q wt = d2[k] * W[p] * f[k * M + p];
                Q sg = s[k * M + p];
                if (k != i) {
                    Q y = sg - c[i];
                    Q h = wt / sqrtq(y * y - d2[i]);
                    if (y < 0) h = -h;
                    mean += h;
                    for (int q = 0; q < M; q++) out[q] += h / (sg - s[i * M + q]);
                }
                Q y = -sg - c[i];
                Q h = -wt / sqrtq(y * y - d2[i]);
                mean += h;
                for (int q = 0; q < M; q++) out[q] += h / (-sg - s[i * M + q]);
            }
        }
        mean /= PI;
        for (int q = 0; q < M; q++) out[q] /= PI;
    }
    // interpolation of f (values at the nodes) at x: f = sum a_j U_j
    Q interp(const Q* f, Q x) const {
        Q r = 0;
        for (int j = 0; j < M; j++) {
            Q a = 0;
            for (int q = 0; q < M; q++) {
                Q th = (q + 1) * PI / (M + 1);
                a += W[q] * f[q] * sinq((j + 1) * th) / sinq(th);
            }
            a *= 2 / PI;
            Q u0 = 1, u1 = 2 * x, u = (j == 0) ? u0 : u1;
            for (int l = 2; l <= j; l++) { u = 2 * x * u1 - u0; u0 = u1; u1 = u; }
            r += a * u;
        }
        return r;
    }
    void solve(Q tol = 1e-31Q, int maxit = 200) {
        std::vector<Q> cn(G), chn(G * M);
        for (it1 = 1; it1 <= maxit; it1++) {
#pragma omp parallel for schedule(dynamic, 4)
            for (int i = 0; i < G; i++) {
                std::vector<Q> o(M);
                Q m;
                apply(i, chi, m, o.data());
                cn[i] = PI * n[i] - m;
                for (int q = 0; q < M; q++) chn[i * M + q] = 1 + o[q];
            }
            Q e = 0;
            for (int i = 0; i < G; i++) {
                e = fmaxq(e, fabsq(cn[i] - c[i]));
                c[i] = cn[i];
                for (int q = 0; q < M; q++) { e = fmaxq(e, fabsq(chn[i * M + q] - chi[i * M + q])); chi[i * M + q] = chn[i * M + q]; }
                // I = (4/pi) d^2 sum w chi (c + d x)
                Q dd = d[i];
                for (int l = 0; l < 60; l++) {
                    Q S = 0;
                    for (int q = 0; q < M; q++) S += W[q] * chi[i * M + q] * (c[i] + dd * X[q]);
                    Q nd = sqrtq(I[i] * PI / 4 / S);
                    Q de = fabsq(nd - dd);
                    dd = nd;
                    if (de < 1e-33Q * dd) break;
                }
                e = fmaxq(e, fabsq(dd - d[i]));
                d[i] = dd; d2[i] = dd * dd;
            }
            setnodes();
            if (e < tol) break;
        }
        // Gamma
        std::vector<Q> b(G * M), gn(G * M);
        int P = 3 * M + 6;
#pragma omp parallel for schedule(dynamic, 4)
        for (int i = 0; i < G; i++) {
            std::vector<Q> f(P);
            for (int p = 0; p < P; p++) {
                Q x = cosq(PI * (2 * p + 1) / (2 * P));
                Q ch = interp(&chi[i * M], x);
                f[p] = d2[i] * (1 - x * x) * ch * ch;
            }
            for (int q = 0; q < M; q++) b[i * M + q] = 0;
            for (int k = 1; k <= 2 * M; k++) {
                Q fk = 0;
                for (int p = 0; p < P; p++) fk += f[p] * cosq(k * PI * (2 * p + 1) / (2 * P));
                fk *= (Q)2 / P;
                for (int q = 0; q < M; q++) {
                    Q th = (q + 1) * PI / (M + 1);
                    b[i * M + q] += fk * sinq(k * th) / sinq(th);  // U_{k-1}(x_q)
                }
            }
            for (int q = 0; q < M; q++) b[i * M + q] *= -3 * PI * n[i] / d[i];
        }
        gh = b;
        Gmean.assign(G, 0);
        for (it2 = 1; it2 <= maxit; it2++) {
            Q e = 0, sc = 0;
#pragma omp parallel for schedule(dynamic, 4)
            for (int i = 0; i < G; i++) {
                std::vector<Q> o(M);
                Q m;
                apply(i, gh, m, o.data());
                Gmean[i] = m;
                for (int q = 0; q < M; q++) gn[i * M + q] = b[i * M + q] + o[q];
            }
            for (int a = 0; a < G * M; a++) { e = fmaxq(e, fabsq(gn[a] - gh[a])); sc = fmaxq(sc, fabsq(gn[a])); }
            gh = gn;
            if (e < tol * sc) break;
        }
        freq.assign(G, 0); bracket.assign(G, 0);
#pragma omp parallel for schedule(dynamic, 4)
        for (int i = 0; i < G; i++) {
            std::vector<Q> o(M);
            Q m;
            apply(i, gh, m, o.data());
            Gmean[i] = m;
            // (3/pi) int v (s - pi n chi) ds ; polynomial of degree <= 2M-2 in x times varrho: quadrature with 2M nodes
            int P2 = 2 * M + 2;
            Q S = 0;
            for (int q = 1; q <= P2; q++) {
                Q th = q * PI / (P2 + 1), x = cosq(th), si = sinq(th);
                Q w = PI / (P2 + 1) * si * si;
                Q ch = interp(&chi[i * M], x);
                S += w * ch * ((c[i] - PI * n[i]) + d[i] * x - PI * n[i] * (ch - 1));
            }
            bracket[i] = 3 / PI * d2[i] * S;
            freq[i] = 8 * (Gmean[i] + bracket[i]);
        }
    }
    // int over the n-th lambda gap of v^e dlambda (e = 3 or 5), dlambda = 2 s ds
    Q vpow(int i, int e) const {
        int P2 = 3 * M + 8;
        Q S = 0;
        for (int q = 1; q <= P2; q++) {
            Q th = q * PI / (P2 + 1), x = cosq(th), si = sinq(th);
            Q w = PI / (P2 + 1) * si * si;
            Q ch = interp(&chi[i * M], x), vv = d2[i] * si * si * ch * ch, t = ch;
            for (int l = 1; l < e; l += 2) t *= vv;
            S += w * t * 2 * (c[i] + d[i] * x);
        }
        return d2[i] * S;
    }
    Q V3() const {
        Q S = 0;
        for (int i = 0; i < G; i++) S += 3 * I[i] * I[i] - 16 * n[i] * vpow(i, 3);
        return S;
    }
    Q moment(int l) const {  // (2/pi) sum_n int v s^l ds
        Q S = 0;
        for (int i = 0; i < G; i++) for (int q = 0; q < M; q++) S += d2[i] * W[q] * chi[i * M + q] * powq(s[i * M + q], l);
        return 2 / PI * S;
    }
    // G(z) for real z outside of the gaps, and q(z) = w(z) - z
    Q Gat(Q z) const {
        Q S = 0;
        for (int k = 0; k < G; k++) for (int p = 0; p < M; p++) {
            Q wt = d2[k] * W[p] * gh[k * M + p], sg = s[k * M + p];
            S += wt / (sg - z) + wt / (-sg - z);
        }
        return S / PI;
    }
    Q qat(Q z) const {
        Q S = 0;
        for (int k = 0; k < G; k++) for (int p = 0; p < M; p++) {
            Q wt = d2[k] * W[p] * chi[k * M + p], sg = s[k * M + p];
            S += wt / (sg - z) + wt / (-sg - z);
        }
        return S / PI;
    }
    Q psi(Q x) const {  // w(z) = x
        Q z = x;
        for (int l = 0; l < 100; l++) { Q y = x - qat(z); Q e = fabsq(y - z); z = y; if (e < 1e-32Q * fabsq(x)) break; }
        return z;
    }
};

// J_2 and int u^2 from the expansion (44.27) of w at infinity, w = z - m_0/z - m_2/z^3 - ...
static inline Q binomq(Q a, int j) { Q r = 1; for (int i = 0; i < j; i++) r *= (a - i) / (i + 1); return r; }
static inline void invariants(const Gaps& g, Q& u2, Q& H, Q& J2) {
    Q m[4]; for (int k = 0; k < 4; k++) m[k] = g.moment(2 * k);
    Q l0 = -2 * m[0];
    Q co[5];
    for (int j = 1; j <= 4; j++) {
        Q r = binomq(0.5Q, j) * powq(-l0, j);
        for (int k = 1; k <= j; k++) r -= m[k - 1] * binomq(-(2 * k - 1) / (Q)2, j - k) * powq(-l0, j - k);
        co[j] = r;
    }
    u2 = -8 * co[2]; H = -16 * co[3]; J2 = -64 * co[4];
}

// the chain of 49.1, 49.2
struct Chain {
    std::vector<int> r; std::vector<long> be, L, s; std::vector<Q> lam, rho;
    int rmin;
    Chain(int J, int rmin_ = 5) : rmin(rmin_) {
        s.push_back(0);
        for (int j = 0; j < J; j++) {
            int e = 0; while ((1L << (2 * (e + 1))) <= j + 1) e++;
            int rr = std::max(rmin, e);
            r.push_back(rr); be.push_back(1L << (rr + 1)); L.push_back(2 * be.back() + 1); s.push_back(s.back() + L.back());
            Q lq = log2q((Q)(j + 1)); lam.push_back(lq); rho.push_back(powq(2, -lq * lq / 8));
        }
    }
};
static inline int tauf(long a) { return __builtin_popcountl(a) & 1 ? -1 : 1; }
