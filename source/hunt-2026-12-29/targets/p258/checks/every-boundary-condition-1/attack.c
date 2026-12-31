// (1) V = 0 on (4^j, 2*4^j], V = mu^2 on (2*4^j, 4^{j+1}]: (P) holds, (F) fails. Expected: (1/N) log R_E(N) oscillates between L/3 and 2L/3 for |E| < 2.
// (2) Liouville function: share of x < N with l(x+i+q) = l(x+i) for 1 <= i <= h, against 2^{-h}.
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(void) {
  long N = 1L << 26;
  signed char *mu2 = malloc(N + 100), *li = malloc(N + 100); char *comp = calloc(N + 100, 1); memset(mu2, 1, N + 100); memset(li, 1, N + 100);
  for (long p = 2; p < N + 100; p++) { if (comp[p]) continue; for (long m = 2 * p; m < N + 100; m += p) comp[m] = 1;
    for (long q = p; q < N + 100; q *= p) { for (long m = q; m < N + 100; m += q) li[m] = -li[m]; if (q > (N + 100) / p) break; }
    if (p <= (N + 100) / p) for (long m = p * p; m < N + 100; m += p * p) mu2[m] = 0; }
  double Es[] = {0.5, 1.3, -1.7}, Ls[] = {0.05868, 0.01984, 0.42813};
  for (int e = 0; e < 3; e++) {
    double a = 1, b = 0, S = 0; long next = 1L << 17; int k = 17; printf("E=%.1f  rate/L at N = 2^k:", Es[e]);
    for (long n = 1; n <= N; n++) {
      int top = 63 - __builtin_clzl(n - 1 > 0 ? n - 1 : 1); double v = (top % 2 == 1) ? mu2[n] : 0;  // n in (2^top, 2^{top+1}]
      double c = (Es[e] - v) * a - b; b = a; a = c;
      if ((n & 7) == 0) { double r = sqrt(a * a + b * b); a /= r; b /= r; S += log(r); }
      if (n == next) { printf("  k=%d: %.4f", k, S / n / Ls[e]); next *= 2; k++; }
    }
    printf("\n");
  }
  long M = 1L << 25; int qs[] = {1, 2, 3, 4, 6}, hs[] = {4, 8, 12, 16};
  for (int i = 0; i < 5; i++) { printf("q=%d:", qs[i]); for (int j = 0; j < 4; j++) { int q = qs[i], h = hs[j]; long cnt = 0, run = 0;
      for (long y = 1; y < M + h; y++) { run = (li[y + q] == li[y]) ? run + 1 : 0; if (y >= h && run >= h) cnt++; }
      printf("   h=%d: %.3e (2^-h = %.3e)", h, (double)cnt / M, pow(2, -h)); } printf("\n"); }
  return 0;
}
