// Tests of Section 6 of SECOND-PROOF.md with the (numerically computed) stationary measure.
// mode 1: deterministic structure: two eigenvalues in I  =>  for every j nu*(J_j)>=3/4 or nu(J_j^R)>=3/4,
//         tau<=n and B_{tau-1}.
// mode 2: Monte Carlo for the first passage: P(tau<=n), E X_n, submartingale property, P(two eigenvalues in I).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
typedef vector<double> vd;
const double PI = acos(-1.0);
const int G = 1 << 15;

static inline double shear(double th, double s) {
  double k = floor(th / PI), x = th - PI * k;
  if (x <= 0 || x >= PI) return th;
  return PI * k + atan2(sin(x), cos(x) + s * sin(x));
}
struct Nu {
  vd F;  // cdf on [0,pi], G+1 points
  double cdf(double t) const {  // extended: cdf(t+pi)=cdf(t)+1
    double k = floor(t / PI), x = (t - k * PI) / PI * G;
    int i = (int)x; if (i >= G) i = G - 1; if (i < 0) i = 0;
    double f = x - i;
    return k + F[i] * (1 - f) + F[i + 1] * f;
  }
  int iters; double err;
  void compute(double E, double lam) {
    F.assign(G + 1, 0);
    for (int i = 0; i <= G; i++) F[i] = (double)i / G;
    vd p[2];
    for (int s = 0; s < 2; s++) { p[s].resize(G + 1); double v = s ? -1 : 1;
      for (int i = 0; i <= G; i++) p[s][i] = shear(PI * i / G, -(E - lam * v)) - PI / 2; }
    vd N(G + 1);
    err = 1; iters = 0;
    for (int it = 0; it < 40000; it++) {
      double c0 = cdf(-PI / 2); err = 0;
      for (int i = 0; i <= G; i++) N[i] = 0.5 * (cdf(p[0][i]) + cdf(p[1][i])) - c0;
      N[0] = 0; N[G] = 1;
      for (int i = 0; i <= G; i++) err = max(err, fabs(N[i] - F[i]));
      F.swap(N); iters++;
      if (err < 1e-9) break;
    }
  }
  double eps() const {  // largest eps such that every arc of length 2 eps has mass <= 1/4 (up to the grid)
    double best = PI; int j = 0;
    for (int i = 0; i < G; i++) {
      while (true) { double m = (j <= G ? F[min(j, G)] : 1 + F[j - G]) - F[i]; if (m > 0.25) break; j++; if (j >= 2 * G) break; }
      best = min(best, PI * (j - 1 - i) / G);
    }
    return best / 2;
  }
  double nu(double a, double b) const { if (b - a >= PI) return 1; if (b <= a) return 0; return cdf(b) - cdf(a); }
  double nustar(double a, double b) const { if (b - a >= PI) return 1; if (b <= a) return 0; return cdf(PI / 2 - a) - cdf(PI / 2 - b); }
};
void leftph(const vector<int>& V, double lam, double E, vd& th) {
  int n = V.size(); th.resize(n + 1); th[0] = 0;
  for (int j = 1; j <= n; j++) th[j] = shear(th[j - 1] + PI / 2, E - lam * V[j - 1]);
}
void rightph(const vector<int>& V, double lam, double E, vd& th) {
  int n = V.size(); th.resize(n + 1); th[n] = PI / 2;
  for (int j = n; j >= 1; j--) th[j - 1] = shear(th[j], -(E - lam * V[j - 1])) - PI / 2;
}
// number of eigenvalues < E of H_[1,n] by Sturm sequence
int sturm(const vector<int>& V, double lam, double E) {
  int c = 0; double q = 1; bool first = true;
  for (int v : V) { q = (lam * v - E) - (first ? 0 : 1 / q); first = false; if (q == 0) q = -1e-300; if (q < 0) c++; }
  return c;
}
int main(int argc, char** argv) {
  int mode = atoi(argv[1]); double lam = atof(argv[2]); int seed = atoi(argv[3]); int samples = atoi(argv[4]);
  mt19937_64 rng(seed); uniform_real_distribution<double> U01(0, 1);
  if (mode == 1) {
    double lamlist_n = atof(argv[5]); int n0 = (int)lamlist_n;
    int tested = 0, bad = 0, skipped = 0; double minmargin = 9; double epsmin = 9, epsmax = 0; double maxiter = 0;
    int edge = argc > 6 ? atoi(argv[6]) : 0;
    for (int s = 0; s < samples; s++) {
      int n = n0 / 2 + (int)(U01(rng) * n0);
      vector<int> V(n); for (auto& v : V) v = U01(rng) < 0.5 ? 1 : -1;
      // eigenvalues by bisection
      vd ev(n); double lo0 = -2 - lam - 1e-9, hi0 = 2 + lam + 1e-9;
      for (int k = 0; k < n; k++) { double lo = k ? ev[k - 1] : lo0, hi = hi0;
        for (int b = 0; b < 52; b++) { double m = (lo + hi) / 2; if (sturm(V, lam, m) <= k) lo = m; else hi = m; } ev[k] = (lo + hi) / 2; }
      // smallest gap (optionally among the upper 15% of the eigenvalues, near the edge)
      int k0 = edge ? (int)(0.85 * n) : 0; int kb = -1; double g = 9;
      for (int k = k0; k + 1 < n; k++) if (ev[k + 1] - ev[k] < g) { g = ev[k + 1] - ev[k]; kb = k; }
      if (kb < 0 || g < 1e-10) { skipped++; continue; }
      double del = g * (1 + 1e-6), E0 = ev[kb] + U01(rng) * g;
      Nu nu; nu.compute(E0, lam); double e = nu.eps(); if (e > 0.999) e = 0.999; double R = 24 / e;
      epsmin = min(epsmin, e); epsmax = max(epsmax, e); maxiter = max(maxiter, (double)nu.iters);
      if (2 * (R + 1) * del > 0.5) { skipped++; continue; }
      vd La, Lb, Ra, Rb; leftph(V, lam, E0 - R * del, La); leftph(V, lam, E0 + R * del, Lb);
      rightph(V, lam, E0 - R * del, Ra); rightph(V, lam, E0 + R * del, Rb);
      tested++;
      int tau = -1; bool ok = true;
      for (int j = 0; j <= n; j++) {
        double x = nu.nustar(Lb[j], La[j]), y = nu.nu(Ra[j], Rb[j]);
        double m = max(x, y); minmargin = min(minmargin, m);
        if (m < 0.75 - 1e-5) ok = false;
        if (j >= 1 && tau < 0 && x >= 0.75) tau = j;
      }
      if (tau < 0) ok = false; else if (nu.nu(Ra[tau - 1], Rb[tau - 1]) < 0.75 - 1e-5) ok = false;
      if (!ok) bad++;
    }
    printf("mode1 lam=%g n~%d edge=%d seed=%d tested=%d skipped=%d violations=%d min_j max(nu*,nu)=%.6f eps in [%.4f,%.4f] maxiter=%g\n", lam, n0, edge, seed, tested, skipped, bad, minmargin, epsmin, epsmax, maxiter);
  } else {
    double E0 = atof(argv[5]), del = atof(argv[6]); int n = atoi(argv[7]);
    Nu nu; nu.compute(E0, lam); double e = min(0.999, nu.eps()), R = 24 / e;
    if (argc > 8) R = atof(argv[8]);
    long hit = 0, two = 0; double EXn = 0; double EX1 = 0; double submin = 9; vd th;
    for (int s = 0; s < samples; s++) {
      double a = 0, b = 0; double mx = 0, x = 0; vector<int> V(n);
      for (int j = 1; j <= n; j++) {
        // submartingale check: mean over the two values of V_j of the new measure >= old measure
        double xo = x, m = 0;
        for (int v = -1; v <= 1; v += 2) { double a2 = shear(a + PI / 2, E0 - R * del - lam * v), b2 = shear(b + PI / 2, E0 + R * del - lam * v); m += 0.5 * nu.nustar(b2, a2); }
        submin = min(submin, m - xo);
        int v = U01(rng) < 0.5 ? 1 : -1; V[j - 1] = v;
        a = shear(a + PI / 2, E0 - R * del - lam * v); b = shear(b + PI / 2, E0 + R * del - lam * v);
        x = nu.nustar(b, a); mx = max(mx, x); if (j == 1) EX1 += x;
      }
      EXn += x; if (mx >= 0.75) hit++;
      if (sturm(V, lam, E0 + del / 2) - sturm(V, lam, E0 - del / 2) >= 2) two++;
    }
    printf("mode2 lam=%g E0=%g delta=%g n=%d R=%.1f: P(tau<=n)=%.5f  (4/3)E X_n=%.5f  P(two ev in I)=%.6f  2P(tau)^2=%.5f  n*R*delta=%.4f  min submart. increment=%.2e (iters %d)\n",
           lam, E0, del, n, R, (double)hit / samples, 4.0 / 3 * EXn / samples, (double)two / samples, 2 * pow((double)hit / samples, 2), n * R * del, submin, nu.iters);
  }
}
