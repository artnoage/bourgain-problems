// Experiment for Lemma 29.3 (Part 5): d = 2, omega_n = n1^2 + th n1 n2 + th^2 n2^2, th = 2^(1/3) (satisfies (DC) with tau = 2).
// Clusters = connected components of the graph |n-n'| + |om_n-om_n'| <= (|n|+|n'|)^rho; weights w = max(om*,Theta)^s - Theta^s.
// All sextuples with two large indices p1, p2 (x = |p1| in [x0,x1)) and four small ones (|.| <= y), all six positions of (p1,p2)
// up to the symmetries n1<->n2, m2<->m3, iota.  Output per class: max |Delta/Omega| x^(rho-2s), smallest |Omega|,
// the maximum of the naive bound (|e(V1)|+|e(V2)|)/|Omega| x^(rho-2s), and the same maximum of |Delta/Omega| for the weights om^s (not constant on clusters).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;
typedef long double ld;
static const ld th = cbrtl(2.0L), th2 = th * th;
struct P2 { int a, b; };
static P2 operator+(P2 p, P2 q) { return {p.a + q.a, p.b + q.b}; }
static P2 operator-(P2 p, P2 q) { return {p.a - q.a, p.b - q.b}; }
static bool eq(P2 p, P2 q) { return p.a == q.a && p.b == q.b; }
int R, W2; ld s_, Th;
vector<int> par; vector<ld> ws, w0;
static inline int id(P2 p) { return (p.a + R) * W2 + p.b + R; }
static int fnd(int x) { while (par[x] != x) x = par[x] = par[par[x]]; return x; }
struct I3 { long a, b, c; };
static inline I3 om3(P2 p) { return {(long)p.a * p.a, (long)p.a * p.b, (long)p.b * p.b}; }
static inline ld val(I3 t) { return (ld)t.a + th * t.b + th2 * t.c; }
static inline I3 comb(P2 a, P2 b, P2 c, P2 d) { I3 A = om3(a), B = om3(b), C = om3(c), D = om3(d); return {A.a + B.a - C.a - D.a, A.b + B.b - C.b - D.b, A.c + B.c - C.c - D.c}; }
int main(int argc, char** argv) {
  ld rho = strtold(argv[1], 0); s_ = strtold(argv[2], 0); Th = strtold(argv[3], 0); R = atoi(argv[4]); int y = atoi(argv[5]);
  W2 = 2 * R + 1; par.resize((size_t)W2 * W2); iota(par.begin(), par.end(), 0);
  vector<ld> om(par.size());
  for (int a = -R; a <= R; a++) for (int b = -R; b <= R; b++) om[id({a, b})] = val(om3({a, b}));
  for (int a = -R; a <= R; a++) for (int b = -R; b <= R; b++) {
    ld n1 = hypotl(a, b); int D = (int)powl(2 * n1 + 40, rho) + 1; int i = id({a, b});
    for (int da = 0; da <= D; da++) for (int db = -D; db <= D; db++) { if (da == 0 && db <= 0) continue; int a2 = a + da, b2 = b + db; if (abs(a2) > R || abs(b2) > R) continue;
      int j = id({a2, b2}); if (hypotl(da, db) + fabsl(om[i] - om[j]) <= powl(n1 + hypotl(a2, b2), rho)) { int u = fnd(i), v = fnd(j); if (u != v) par[u] = v; } } }
  vector<ld> mx(par.size(), 0); vector<int> sz(par.size(), 0); vector<P2> lo(par.size(), {R, R}), hi(par.size(), {-R, -R});
  for (int a = -R; a <= R; a++) for (int b = -R; b <= R; b++) { int i = id({a, b}), r = fnd(i); mx[r] = max(mx[r], om[i]); sz[r]++; lo[r] = {min(lo[r].a, a), min(lo[r].b, b)}; hi[r] = {max(hi[r].a, a), max(hi[r].b, b)}; }
  ws.resize(par.size()); w0.resize(par.size()); int big = 0, diam = 0; long nontriv = 0, tot = 0;
  for (int a = -R; a <= R; a++) for (int b = -R; b <= R; b++) { int i = id({a, b}), r = fnd(i); par[i] = r; ws[i] = powl(max(mx[r], Th), s_) - powl(Th, s_); w0[i] = powl(max(om[i], Th), s_) - powl(Th, s_);
    if (hypotl(a, b) < R - 40) { tot++; if (sz[r] > 1) nontriv++; big = max(big, sz[r]); diam = max(diam, max(hi[r].a - lo[r].a, hi[r].b - lo[r].b)); } }
  printf("rho=%.2Lf s=%.1Lf Theta=%.0Lf R=%d y=%d: %ld of %ld points in clusters with more than one point, largest cluster %d points, largest extent %d\n", rho, s_, Th, R, y, nontriv, tot, big, diam);
  vector<P2> Y; for (int a = -y; a <= y; a++) for (int b = -y; b <= y; b++) if (a * a + b * b <= y * y) Y.push_back({a, b});
  const char* nm[6] = {"C(n1,n3)", "C(n1,m2)", "C(m1,n3)", "C(m1,m2)", "B(n1,n2)", "B(n1,m1)"};
  int lim = R - 6 * y - 2;
  vector<int> xs; for (int x = lim; x >= 20; x /= 2) xs.push_back(x); reverse(xs.begin(), xs.end());
  for (size_t q = 0; q + 1 < xs.size(); q++) {
    int x0 = xs[q], x1 = xs[q + 1];
    vector<P2> A; for (int a = -x1; a <= x1; a++) for (int b = -x1; b <= x1; b++) { ld r = hypotl(a, b); if (r >= x0 && r < x1) A.push_back({a, b}); }
    for (int c = 0; c < 6; c++) {
      ld best = 0, naive = 0, unw = 0, omin = 1e30, slack = 0; P2 arg[6] = {}; ld argO = 0, argO1 = 0;
      // sub-classes: same cluster and opposite signs (D2 for the sextuple)
      ld bestC2a = 0, naiveC2a = 0, ominC2a = 1e30; long cntC2a = 0;
      #pragma omp parallel for schedule(dynamic, 256)
      for (size_t ip = 0; ip < A.size(); ip++) {
        P2 P = A[ip]; ld lb = 0, ln = 0, lu = 0, lo_ = 1e30, lb2 = 0, ln2 = 0, lo2 = 1e30, sl = 0; long lc = 0; P2 la[6]; ld lO = 0, lO1 = 0;
        for (P2 e1 : Y) for (P2 e2 : Y) for (P2 e3 : Y) for (P2 e4 : Y) {
          P2 n1, n2, n3, m1, m2, m3;
          switch (c) {
            case 0: n1 = P; n2 = e1; m1 = e2; m2 = e3; m3 = e4; n3 = m1 + m2 + m3 - n1 - n2; break;
            case 1: n1 = P; n2 = e1; m1 = e2; n3 = e3; m3 = e4; m2 = n1 + n2 + n3 - m1 - m3; break;
            case 2: m1 = P; n1 = e1; n2 = e2; m2 = e3; m3 = e4; n3 = m1 + m2 + m3 - n1 - n2; break;
            case 3: m1 = P; n1 = e1; n2 = e2; n3 = e3; m3 = e4; m2 = n1 + n2 + n3 - m1 - m3; break;
            case 4: n1 = P; m1 = e1; n3 = e2; m2 = e3; m3 = e4; n2 = m1 + m2 + m3 - n1 - n3; break;
            default: n1 = P; n2 = e1; n3 = e2; m2 = e3; m3 = e4; m1 = n1 + n2 + n3 - m2 - m3; break;
          }
          P2 l = n1 + n2 - m1;
          I3 t1 = comb(n1, n2, m1, l), t2 = comb(l, n3, m2, m3), t = {t1.a + t2.a, t1.b + t2.b, t1.c + t2.c};
          if (t.a == 0 && t.b == 0 && t.c == 0) continue;
          bool z1 = t1.a == 0 && t1.b == 0 && t1.c == 0, z2 = t2.a == 0 && t2.b == 0 && t2.c == 0;
          ld O = val(t), O1 = val(t1), O2 = val(t2);
          ld x = max(max(hypotl(n1.a, n1.b), hypotl(n2.a, n2.b)), max(max(hypotl(n3.a, n3.b), hypotl(m1.a, m1.b)), max(hypotl(m2.a, m2.b), hypotl(m3.a, m3.b))));
          ld nf = powl(x, rho - 2 * s_);
          const vector<ld>& w = ws;
          ld g1 = w[id(n1)] + w[id(n2)] - w[id(m1)] - w[id(l)], g2 = w[id(l)] + w[id(n3)] - w[id(m2)] - w[id(m3)];
          ld e_1 = z1 ? 0 : g1 / O1, e_2 = z2 ? 0 : g2 / O2, g = g1 + g2;
          ld r;                                               // Delta/Omega by (29.4), without cancellation
          if (z1 || z2) r = fabsl(g) / (O * O); else r = min(fabsl(g / (O * O2) - g1 / (O1 * O2)), fabsl(-g / (O * O1) + g2 / (O1 * O2)));
          ld direct = fabsl((e_2 - e_1) / O); sl = max(sl, fabsl(direct - r) * nf);
          ld nv = (fabsl(e_1) + fabsl(e_2)) / fabsl(O);
          ld h1 = w0[id(n1)] + w0[id(n2)] - w0[id(m1)] - w0[id(l)], h2 = w0[id(l)] + w0[id(n3)] - w0[id(m2)] - w0[id(m3)];
          ld uu = fabsl(((z2 ? 0 : h2 / O2) - (z1 ? 0 : h1 / O1)) / O);
          if (r * nf > lb) { lb = r * nf; la[0] = n1; la[1] = n2; la[2] = n3; la[3] = m1; la[4] = m2; la[5] = m3; lO = O; lO1 = O1; }
          ln = max(ln, nv * nf); lu = max(lu, uu * nf); lo_ = min(lo_, fabsl(O));
          bool opp = c == 1 || c == 2 || c == 5; P2 Pp = c == 0 || c == 2 ? n3 : c == 4 ? n2 : c == 5 ? m1 : m2;
          if (opp && c != 5 && par[id(P)] == par[id(Pp)] && par[id(P)] != par[id(l)]) { lc++; lb2 = max(lb2, r * nf); ln2 = max(ln2, nv * nf); lo2 = min(lo2, fabsl(O)); }
        }
        #pragma omp critical
        { if (lb > best) { best = lb; copy(la, la + 6, arg); argO = lO; argO1 = lO1; } naive = max(naive, ln); unw = max(unw, lu); omin = min(omin, lo_); bestC2a = max(bestC2a, lb2); naiveC2a = max(naiveC2a, ln2); ominC2a = min(ominC2a, lo2); cntC2a += lc; slack = max(slack, sl); }
      }
      printf("x in [%4d,%4d) %s: max |D/O|x^(rho-2s) = %9.3Lg at n=(%d,%d)(%d,%d)(%d,%d) m=(%d,%d)(%d,%d)(%d,%d), O=%.3Lg, O1=%.3Lg | naive %9.3Lg | weights om^s %9.3Lg | min|O| %.2Lg | rounding %.1Lg", x0, x1, nm[c], best,
        arg[0].a, arg[0].b, arg[1].a, arg[1].b, arg[2].a, arg[2].b, arg[3].a, arg[3].b, arg[4].a, arg[4].b, arg[5].a, arg[5].b, argO, argO1, naive, unw, omin, slack);
      if (cntC2a) printf(" || C2a: %ld cases, max %.3Lg, naive %.3Lg, min|O| %.2Lg", cntC2a, bestC2a, naiveC2a, ominC2a);
      printf("\n"); fflush(stdout);
    }
  }
}
