// Sanity check of Theorem 2(b): number of eigenvalues of H_[1,n] in [E0, E0+L/n] and in the adjacent interval.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
using namespace std;
int main(int argc, char** argv) {
  double lam = atof(argv[1]), E0 = atof(argv[2]), L = atof(argv[3]); int n = atoi(argv[4]); int S = atoi(argv[5]);
  mt19937_64 rng(atoi(argv[6])); vector<double> d(n);
  double m1 = 0, m2 = 0, c12 = 0, mb = 0; long h[6] = {0, 0, 0, 0, 0, 0};
  auto cnt = [&](double E) { int c = 0; double q = d[0] - E; if (q == 0) q = -1e-300; if (q < 0) c++;
    for (int i = 1; i < n; i++) { q = d[i] - E - 1 / q; if (q == 0) q = -1e-300; if (q < 0) c++; } return c; };
  for (int s = 0; s < S; s++) { for (auto& x : d) x = (rng() >> 40 & 1) ? lam : -lam;
    int a = cnt(E0 - L / n), b = cnt(E0), c = cnt(E0 + L / n); int x = c - b, y = b - a;
    m1 += x; m2 += (double)x * x; c12 += (double)x * y; mb += y; h[x > 5 ? 5 : x]++; }
  m1 /= S; m2 /= S; c12 /= S; mb /= S;
  printf("lam=%g E0=%g L=%g n=%d: mean %.4f (left %.4f) var %.4f cov %.4f | P(0)=%.4f e^-m=%.4f | P(1)=%.4f m e^-m=%.4f | P(2)=%.4f %.4f | P(3)=%.4f %.4f\n",
         lam, E0, L, n, m1, mb, m2 - m1 * m1, c12 - m1 * mb, (double)h[0] / S, exp(-m1), (double)h[1] / S, m1 * exp(-m1), (double)h[2] / S, m1 * m1 / 2 * exp(-m1), (double)h[3] / S, m1 * m1 * m1 / 6 * exp(-m1));
}
