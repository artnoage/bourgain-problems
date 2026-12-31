// Many energies: |(1/N) log R_E(N) - L(E)| for V = lambda mu^2, with L(E) from independent random Mirsky windows (log norm growth of a generic vector).
// Also the smallest growth rate for lambda*liouville. Evidence only.
#include <math.h>
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint64_t s0 = 7;
static uint64_t rnd(void) { s0 += 0x9E3779B97F4A7C15ULL; uint64_t z = s0; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; return z ^ (z >> 31); }
enum { B = 16 };
static void run(const float *V, long N, const double *E, int nE, double *out) {
#pragma omp parallel for schedule(dynamic, 1)
  for (int e0 = 0; e0 < nE; e0 += B) {
    double a[B], b[B], S[B], x[B]; for (int j = 0; j < B; j++) { a[j] = 1; b[j] = 0; S[j] = 0; x[j] = E[e0 + j < nE ? e0 + j : nE - 1]; }
    for (long n = 1; n <= N; n++) {
      double v = V[n]; for (int j = 0; j < B; j++) { double c = (x[j] - v) * a[j] - b[j]; b[j] = a[j]; a[j] = c; }
      if ((n & 15) == 0 || n == N) for (int j = 0; j < B; j++) { double r = sqrt(a[j] * a[j] + b[j] * b[j]); a[j] /= r; b[j] /= r; S[j] += log(r); }
    }
    for (int j = 0; j < B && e0 + j < nE; j++) out[e0 + j] = S[j] / N;
  }
}
static int cmp(const void *p, const void *q) { double a = *(double *)p, b = *(double *)q; return (a > b) - (a < b); }
int main(void) {
  long N = 4000000; int nE = 2000;
  signed char *mu2 = malloc(N + 1), *li = malloc(N + 1); memset(mu2, 1, N + 1); memset(li, 1, N + 1); char *comp = calloc(N + 1, 1);
  for (long p = 2; p <= N; p++) { if (comp[p]) continue; for (long m = 2 * p; m <= N; m += p) comp[m] = 1;
    for (long q = p; q <= N; q *= p) { for (long m = q; m <= N; m += q) li[m] = -li[m]; if (q > N / p) break; }
    if (p <= N / p) for (long m = p * p; m <= N; m += p * p) mu2[m] = 0; }
  float *V = malloc((N + 1) * sizeof(float)), *W = malloc((N + 1) * sizeof(float));
  char *eta = malloc(N + 1); memset(eta, 1, N + 1);
  for (long p = 2; p <= 100000; p++) { if (p <= N && comp[p]) continue; uint64_t q = (uint64_t)p * p; for (uint64_t m = 1 + rnd() % q; m <= (uint64_t)N; m += q) eta[m] = 0; }
  double *E = malloc(nE * 8), *g = malloc(nE * 8), *L = malloc(nE * 8), *d = malloc(nE * 8);
  double lams[] = {0.3, 1.0, 3.0};
  for (int l = 0; l < 3; l++) {
    double lam = lams[l]; for (int e = 0; e < nE; e++) E[e] = -2.1 + (4.2 + lam) * (e + 0.37) / nE;
    for (long n = 1; n <= N; n++) { V[n] = lam * mu2[n]; W[n] = lam * eta[n]; }
    run(V, N, E, nE, g); run(W, N, E, nE, L);
    double mn = 1e9; for (int e = 0; e < nE; e++) { d[e] = fabs(g[e] - L[e]); if (g[e] < mn) mn = g[e]; }
    qsort(d, nE, 8, cmp);
    printf("lambda=%.1f mu^2: %d energies, N=%ld: |rate - L|: median %.2e, 99%% %.2e, max %.2e;  smallest rate %.5f\n", lam, nE, N, d[nE / 2], d[nE * 99 / 100], d[nE - 1], mn);
    for (long n = 1; n <= N; n++) V[n] = lam * li[n]; for (int e = 0; e < nE; e++) E[e] = -2.0 - lam + (4.0 + 2 * lam) * (e + 0.37) / nE;
    run(V, N, E, nE, g); for (long n = 1; n <= N; n++) W[n] = (rnd() >> 63) ? lam : -lam; run(W, N, E, nE, L);
    mn = 1e9; for (int e = 0; e < nE; e++) { d[e] = fabs(g[e] - L[e]); if (g[e] < mn) mn = g[e]; }
    qsort(d, nE, 8, cmp);
    printf("lambda=%.1f liouville against one sample of independent signs: median %.2e, 99%% %.2e, max %.2e;  smallest rate %.5f\n", lam, d[nE / 2], d[nE * 99 / 100], d[nE - 1], mn);
  }
  return 0;
}
