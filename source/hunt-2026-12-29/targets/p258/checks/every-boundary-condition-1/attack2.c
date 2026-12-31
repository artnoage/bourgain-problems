// Non-ergodic limit measure: blocks of length ceil(sqrt(n)) at n, alternately 0 and mu^2 (lambda = 1). Expected rate (L_0 + L)/2.
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(void) {
  long N = 100000000; signed char *V = malloc(N + 1), *mu2 = malloc(N + 1); memset(mu2, 1, N + 1);
  for (long p = 2; p * p <= N; p++) { int pr = 1; for (long d = 2; d * d <= p; d++) if (p % d == 0) { pr = 0; break; } if (pr) for (long m = p * p; m <= N; m += p * p) mu2[m] = 0; }
  long n = 1; int on = 0; while (n <= N) { long len = (long)ceil(sqrt((double)n)); for (long i = 0; i < len && n <= N; i++, n++) V[n] = on ? mu2[n] : 0; on = !on; }
  double Es[] = {0.5, 1.3, -1.7, 2.6}, Ls[] = {0.058679, 0.019840, 0.428132, 0.104646};
  for (int e = 0; e < 4; e++) {
    double E = Es[e], L0 = fabs(E) > 2 ? log((fabs(E) + sqrt(E * E - 4)) / 2) : 0, a = 1, b = 0, S = 0; printf("E=%.1f:", E);
    for (long m = 1; m <= N; m++) { double c = (E - V[m]) * a - b; b = a; a = c; if ((m & 7) == 0) { double r = sqrt(a * a + b * b); a /= r; b /= r; S += log(r); }
      if (m == 1000000 || m == 10000000 || m == N) printf("  %.0e: %.5f", (double)m, S / m); }
    printf("   predicted %.5f\n", 0.5 * (L0 + Ls[e]));
  }
  return 0;
}
