// Targeted search for Lemma 29.3, case C2a: sextuples with very small Omega and large x (d = 2, om_n = n1^2 + th n1 n2 + th^2 n2^2, th = 2^(1/3)).
// n1 = P, m2 = P' = P + a + b (opposite signs), l = P + a, a = n2 - m1, b = n3 - m3, all of n2, m1, n3, m3 of modulus <= y.
// For every small 4-tuple the points P with x0 <= |p| < 2 x0 and the smallest |Omega| are taken from a sample.  Clusters by a local search with the exponent rho.
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <set>
#include <algorithm>
#include <random>
using namespace std;
typedef long double ld; typedef long long ll;
static const ld th = cbrtl(2.0L), th2 = th * th;
struct P2 { ll a, b; bool operator<(const P2& o) const { return a < o.a || (a == o.a && b < o.b); } };
static P2 operator+(P2 p, P2 q) { return {p.a + q.a, p.b + q.b}; }
static P2 operator-(P2 p, P2 q) { return {p.a - q.a, p.b - q.b}; }
static ld om(P2 p) { return (ld)(p.a * p.a) + th * (p.a * p.b) + th2 * (p.b * p.b); }
static ld len(P2 p) { return hypotl(p.a, p.b); }
static ld lin(P2 p, P2 q, P2 r, P2 s) { return (ld)(p.a * p.a + q.a * q.a - r.a * r.a - s.a * s.a) + th * (p.a * p.b + q.a * q.b - r.a * r.b - s.a * s.b) + th2 * (p.b * p.b + q.b * q.b - r.b * r.b - s.b * s.b); }
static ld dom(P2 n, P2 e) { return 2 * ((n.a + th * n.b / 2) * e.a + (th * n.a / 2 + th2 * n.b) * e.b) + om(e); }   // om(n+e) - om(n)
static set<P2> cluster(P2 s, ld rho) {
  set<P2> S{s}; vector<P2> st{s};
  while (!st.empty() && S.size() < 5000) {
    P2 n = st.back(); st.pop_back(); ld G1 = n.a + th * n.b / 2, G2 = th * n.a / 2 + th2 * n.b, r = powl(2 * len(n) + 1000, rho) + 1; bool sw = fabsl(G2) < fabsl(G1); int R = (int)r + 1;
    for (int t = -R; t <= R; t++) {
      ld A = sw ? G1 : G2, B = sw ? G2 : G1; ll c = llroundl(-B * t / A);
      for (ll u = c - 4; u <= c + 4; u++) { P2 e = sw ? P2{u, t} : P2{t, u}; if (e.a == 0 && e.b == 0) continue; P2 q = n + e;
        if (len(e) + fabsl(dom(n, e)) <= powl(len(n) + len(q), rho) && S.insert(q).second) st.push_back(q); } } }
  return S;
}
int main(int argc, char** argv) {
  ld rho = strtold(argv[1], 0), s = strtold(argv[2], 0); int y = atoi(argv[3]), samples = atoi(argv[4]);
  vector<P2> Y; for (int a = -y; a <= y; a++) for (int b = -y; b <= y; b++) if (a * a + b * b <= y * y) Y.push_back({a, b});
  vector<array<P2, 4>> T; for (P2 n2 : Y) for (P2 m1 : Y) for (P2 n3 : Y) for (P2 m3 : Y) { P2 a = n2 - m1, d = a + (n3 - m3); if (a.a * d.b - a.b * d.a != 0) T.push_back({n2, m1, n3, m3}); }
  for (ld x0 : {1e3L, 1e4L, 1e5L, 1e6L}) {
    ld mO = 1e30, nv = 0, tr = 0, tr2 = 0, o1 = 1e30; long cnt = 0, notC2a = 0, big = 0; P2 arg[6] = {}; ld aO = 0;
    #pragma omp parallel for schedule(dynamic, 16)
    for (size_t i = 0; i < T.size(); i++) {
      auto [n2, m1, n3, m3] = T[i]; P2 a = n2 - m1, b = n3 - m3, d = a + b; mt19937_64 rng(1000003 * i + (size_t)x0);
      ld q1 = -2 * (d.a + th * d.b / 2), q2 = -2 * (th * d.a / 2 + th2 * d.b), c0 = lin(n2, n3, m1, m3) - om(d); bool sw = fabsl(q2) < fabsl(q1);
      ld best = 1e30; P2 P{0, 0}; ld f = hypotl(q1, q2) / max(fabsl(q1), fabsl(q2)); uniform_int_distribution<ll> U((ll)(x0 / f) + 1, (ll)(2 * x0 / f) - 1);
      for (int k = 0; k < samples; k++) { ll t = U(rng) * (rng() & 1 ? 1 : -1); ll u = llroundl(-(c0 + t * (sw ? q2 : q1)) / (sw ? q1 : q2)); P2 c = sw ? P2{u, t} : P2{t, u};
        ld O = c0 + c.a * q1 + c.b * q2; if (fabsl(O) < fabsl(best) && O != 0) { best = O; P = c; } }
      P2 l = P + a, Q = l + b; ld O1 = lin(P, n2, m1, l), O2 = lin(l, n3, Q, m3), O = lin(P, n2, m1, l) + lin(l, n3, Q, m3), x = max(len(P), len(Q));
      set<P2> C = cluster(P, rho), D; bool same = C.count(Q), lin_ = C.count(l); if (!lin_) D = cluster(l, rho);
      ld m = 0, ml = 0; for (P2 p : C) m = max(m, om(p)); for (P2 p : D) ml = max(ml, om(p));
      if (O == 0) continue;
      #pragma omp critical
      { big = max(big, (long)max(C.size(), D.size()));
        if (!same || lin_) notC2a++; else {
          ld g1 = powl(m / (x * x), s) - powl(ml / (x * x), s), t = fabsl(g1 / (O1 * O2)) * powl(x, rho), v = fabsl(g1) * (1 / fabsl(O1) + 1 / fabsl(O2)) / fabsl(O) * powl(x, rho);
          cnt++; mO = min(mO, fabsl(O)); o1 = min(o1, min(fabsl(O1), fabsl(O2)) / powl(x, rho)); nv = max(nv, v); tr2 = max(tr2, t * powl(x, 2 - rho));
          if (t > tr) { tr = t; arg[0] = P; arg[1] = n2; arg[2] = n3; arg[3] = m1; arg[4] = Q; arg[5] = m3; aO = O; } } }
    }
    printf("rho=%.2Lf y=%d x~%.0e: %ld sextuples of type C2a (%ld others), min|O|=%.2Le, largest cluster %ld, min|O_i|/x^rho=%.2Lg | max of (|e(V1)|+|e(V2)|)/|O| x^(rho-2s) = %.3Lg | max |Delta/O| x^(rho-2s) = %.3Lg, max |Delta/O| x^(2-2s) = %.3Lg | at P=(%lld,%lld) n2=(%lld,%lld) n3=(%lld,%lld) m1=(%lld,%lld) P'=(%lld,%lld) m3=(%lld,%lld) O=%.2Le\n",
      rho, y, (double)x0, cnt, notC2a, mO, big, o1, nv, tr, tr2, arg[0].a, arg[0].b, arg[1].a, arg[1].b, arg[2].a, arg[2].b, arg[3].a, arg[3].b, arg[4].a, arg[4].b, arg[5].a, arg[5].b, aO); fflush(stdout);
  }
}
