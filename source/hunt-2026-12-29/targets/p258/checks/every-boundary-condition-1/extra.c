// (a) a potential whose limit measure is NOT ergodic: blocks of length ~ (log k)^3, alternately 0 and lambda*mu^2.
//     Theorem 2.2 predicts the rate (L_0(E)+L(E))/2, L_0 = arccosh^+(|E|/2).
// (b) the decaying solution u_E for lambda*mu^2 (backward recursion): -(1/n) log|(u(n),u(n+1))| against L(E) (Step 6 of the proof).
// (c) Liouville against independent signs; Moebius against the Chowla measure (mu^2 with independent signs).
// Evidence only.
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint64_t s0 = 42;
static uint64_t rnd(void) { s0 += 0x9E3779B97F4A7C15ULL; uint64_t z = s0; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; return z ^ (z >> 31); }
static double growth(const float *V, long N, double E, const char *lab) {
  double a = 1, b = 0, S = 0; long next = 1000; printf("   %-34s", lab);
  for (long n = 1; n <= N; n++) {
    double c = (E - V[n]) * a - b; b = a; a = c;
    if ((n & 7) == 0 || n == next) { double r = hypot(a, b); a /= r; b /= r; S += log(r); }
    if (n == next) { printf(" %.0e:%.5f", (double)n, S / n); next *= 10; }
  }
  printf("\n"); return S / N;
}
int main(void) {
  long N = 10000000; double lam = 1.0;
  signed char *mu = malloc(N + 1), *li = malloc(N + 1); memset(mu, 1, N + 1); memset(li, 1, N + 1); char *comp = calloc(N + 1, 1);
  for (long p = 2; p <= N; p++) { if (comp[p]) continue;
    for (long m = p; m <= N; m += p) { if (m > p) comp[m] = 1; mu[m] = -mu[m]; }
    for (long q = p; q <= N; q *= p) { for (long m = q; m <= N; m += q) li[m] = -li[m]; if (q > N / p) break; }
    if (p <= N / p) for (long m = p * p; m <= N; m += p * p) mu[m] = 0; }
  float *V = malloc((N + 1) * sizeof(float));
  double Es[] = {0.5, 1.3, -1.7, 2.6}, Lm[] = {0.05868, 0.01980, 0.42813, 0.10465};
  for (int e = 0; e < 4; e++) {
    double E = Es[e], L0 = fabs(E) > 2 ? acosh(fabs(E) / 2) : 0; printf("E = %.2f\n", E);
    long n = 1, k = 1; int on = 0;
    while (n <= N) { long len = (long)ceil(pow(log(k + 2.0), 3)); for (long i = 0; i < len && n <= N; i++, n++) V[n] = on ? lam * mu[n] * mu[n] : 0; on = !on; k++; }
    growth(V, N, E, "(a) blocks 0 / lambda mu^2:"); printf("       predicted (L_0+L)/2 = %.5f\n", 0.5 * (L0 + Lm[e]));
    // (b)
    { long Nb = 2000000; double a = 1, b = 0.3, S = 0; // (u(n), u(n+1)) going down
      double *lg = malloc((Nb + 1) * sizeof(double));
      for (long m = Nb; m >= 1; m--) { double c = (E - lam * mu[m] * mu[m]) * a - b; b = a; a = c; double r = hypot(a, b); a /= r; b /= r; S += log(r); lg[m - 1] = S; }
      // after the step m: (u(m-1), u(m)) has log norm lg[m-1]
      printf("   (b) decaying solution, rate -(1/n)log|U(n)|/|U(0)|:"); for (long m = 1000; m <= 1000000; m *= 10) printf(" %.0e:%.5f", (double)m, (lg[0] - lg[m]) / m); printf("  (L = %.5f)\n", Lm[e]); free(lg); }
    // (c)
    for (long i = 1; i <= N; i++) V[i] = lam * li[i]; growth(V, N, E, "(c) Liouville:");
    for (long i = 1; i <= N; i++) V[i] = (rnd() >> 63) ? lam : -lam; growth(V, N, E, "    independent signs:");
    for (long i = 1; i <= N; i++) V[i] = lam * mu[i]; growth(V, N, E, "    Moebius:");
    for (long i = 1; i <= N; i++) V[i] = mu[i] ? ((rnd() >> 63) ? lam : -lam) : 0; growth(V, N, E, "    mu^2 with independent signs:");
  }
  return 0;
}
