// Monte Carlo sanity check of the size of P(two eigenvalues in I), averaged over the position of I in a window.
// For a sample with eigenvalues e_1<e_2<..., the measure of {x : [x,x+delta] contains >=2 eigenvalues} is about
// sum_k (delta-(e_{k+1}-e_k))_+ (k-triples are counted twice; negligible).  Output: P / (n delta)^2 per window.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
using namespace std;
int main(int argc, char** argv) {
  double lam = atof(argv[1]); int n = atoi(argv[2]); int samples = atoi(argv[3]); int seed = atoi(argv[4]);
  const int W = 12; double top = 2 + lam, w = 2 * top / W;
  double dl[5] = {1e-3, 1e-4, 1e-5, 1e-6, 1e-7};
  vector<vector<double>> acc(5, vector<double>(W, 0)); vector<double> cnt(W, 0);
  mt19937_64 rng(seed); vector<double> d(n), e(n);
  for (int s = 0; s < samples; s++) {
    for (auto& x : d) x = (rng() & (1ull << 40)) ? lam : -lam;
    auto count = [&](double E) { int c = 0; double q = d[0] - E; if (q == 0) q = -1e-300; if (q < 0) c++;
      for (int i = 1; i < n; i++) { q = d[i] - E - 1 / q; if (q == 0) q = -1e-300; if (q < 0) c++; } return c; };
    // recursive bisection to isolate all eigenvalues
    vector<double> lo(n, -top - 1e-9), hi(n, top + 1e-9);
    for (int k = 0; k < n; k++) {
      if (k && lo[k] < e[k - 1] - 1e-13) lo[k] = e[k - 1] - 1e-13;
      double a = lo[k], b = hi[k];
      while (b - a > 3e-14 * 4) { double m = (a + b) / 2; if (m <= a || m >= b) break; int c = count(m); if (c <= k) { a = m; } else { b = m; for (int r = k + 1; r < c && r < n; r++) if (m < hi[r]) hi[r] = m; } if (c < n && c > k) {} if (c < n && lo[c] < m) lo[c] = m; }
      e[k] = (a + b) / 2;
    }
    for (int k = 0; k + 1 < n; k++) { int b = (int)((e[k] + top) / w); if (b < 0) b = 0; if (b >= W) b = W - 1; cnt[b]++;
      double g = e[k + 1] - e[k]; for (int t = 0; t < 5; t++) if (g < dl[t]) acc[t][b] += dl[t] - g; }
  }
  for (int t = 0; t < 5; t++) { printf("lam=%g n=%d seed=%d delta=%.0e P/(n delta)^2 by window:", lam, n, seed, dl[t]);
    for (int b = 0; b < W; b++) printf(" %.3f", acc[t][b] / samples / w / (n * dl[t]) / (n * dl[t])); printf("\n"); }
  printf("lam=%g n=%d dens^2/2:", lam, n); for (int b = 0; b < W; b++) { double r = cnt[b] / samples / n / w; printf(" %.3f", r * r / 2); } printf("\n");
}
