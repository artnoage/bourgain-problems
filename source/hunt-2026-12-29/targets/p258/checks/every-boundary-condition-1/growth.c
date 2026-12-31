// Theorem 2.4, numerically: (1/n) log R_E(n) for V = lambda mu^2 (and lambda mu, lambda liouville),
// against L(E) from random windows of the Mirsky measure (independent random residues xi_p).
// Evidence only. Double precision with renormalisation; the products are in SL(2,R), so growth is computed stably.
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t s[2] = {0x9E3779B97F4A7C15ULL, 0xD1B54A32D192ED03ULL};
static uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static uint64_t rnd(void) { // xoroshiro128+
  uint64_t a = s[0], b = s[1], r = a + b;
  b ^= a; s[0] = rotl(a, 24) ^ b ^ (b << 16); s[1] = rotl(b, 37);
  return r;
}

int main(int argc, char **argv) {
  double lam = atof(argv[1]);
  long Nmax = atol(argv[2]);
  int windows = atoi(argv[3]);
  long W = atol(argv[4]);
  int nE = argc - 5;
  double *E = malloc(nE * sizeof(double));
  for (int i = 0; i < nE; i++) E[i] = atof(argv[5 + i]);

  // sieve: Omega parity and squarefreeness up to Nmax
  signed char *mu = malloc(Nmax + 1), *li = malloc(Nmax + 1);
  memset(mu, 1, Nmax + 1); memset(li, 1, Nmax + 1);
  char *comp = calloc(Nmax + 1, 1);
  for (long p = 2; p <= Nmax; p++) {
    if (comp[p]) continue;
    for (long m = p; m <= Nmax; m += p) { if (m > p) comp[m] = 1; mu[m] = -mu[m]; }
    for (long q = p; q <= Nmax; q *= p) { for (long m = q; m <= Nmax; m += q) li[m] = -li[m]; if (q > Nmax / p) break; }
    if (p <= Nmax / p) for (long m = p * p; m <= Nmax; m += p * p) mu[m] = 0;
  }
  for (int e = 0; e < nE; e++) {
    for (int kind = 0; kind < 3; kind++) {
      double a = 1, b = 0, S = 0; // (psi(n+1), psi(n))
      printf("E=%.4f %s:", E[e], kind == 0 ? "mu^2     " : kind == 1 ? "mu       " : "liouville");
      long next = 100;
      for (long n = 1; n <= Nmax; n++) {
        double v = lam * (kind == 0 ? mu[n] * mu[n] : kind == 1 ? mu[n] : li[n]);
        double c = (E[e] - v) * a - b; b = a; a = c;
        if ((n & 15) == 0 || n == next) { double r = hypot(a, b); a /= r; b /= r; S += log(r); }
        if (n == next) { printf(" %ld:%.5f", n, S / n); next *= 10; }
      }
      printf("\n");
    }
  }
  // random windows
  long P = 200000; // primes up to P; larger primes give a zero in a window of length W with probability < W/P
  char *c2 = calloc(P + 1, 1); long np = 0; long *pr = malloc((P + 1) * sizeof(long));
  for (long p = 2; p <= P; p++) { if (c2[p]) continue; pr[np++] = p; for (long m = p * p; m <= P; m += p) c2[m] = 1; }
  double *sum = calloc(nE, sizeof(double)), *sq = calloc(nE, sizeof(double));
  char *eta = malloc(W + 1);
  for (int w = 0; w < windows; w++) {
    memset(eta, 1, W + 1);
    for (long i = 0; i < np; i++) {
      uint64_t p2 = (uint64_t)pr[i] * pr[i];
      uint64_t x = rnd() % p2; // position of the first zero caused by p, in {0,...,p^2-1}
      for (uint64_t m = x; m < (uint64_t)W; m += p2) eta[m] = 0;
    }
    for (int e = 0; e < nE; e++) {
      double a = 1, b = 0, S = 0;
      for (long n = 0; n < W; n++) {
        double c = (E[e] - lam * eta[n]) * a - b; b = a; a = c;
        if ((n & 15) == 15) { double r = hypot(a, b); a /= r; b /= r; S += log(r); }
      }
      S += log(hypot(a, b));
      sum[e] += S / W; sq[e] += (S / W) * (S / W);
    }
  }
  for (int e = 0; e < nE; e++) {
    double m = sum[e] / windows, v = sq[e] / windows - m * m;
    printf("E=%.4f random Mirsky windows: L=%.6f +- %.6f (standard error), sd of one window %.6f\n", E[e], m, sqrt(v / windows), sqrt(v));
  }
  return 0;
}
