// L(E) by the Thouless formula, from eigenvalue counts only (Sturm), for lambda*mu^2:
//   L(E) = int log|x-E| dN(x) = log(b-E)(1-N(E)) + log(E-a)N(E) - int (N(E+e^s)-N(E)) ds - int (N(E)-N(E-e^s)) ds.
// N(x) from random windows of the Mirsky measure. No transfer matrix norm at the energy E is used. Evidence only.
#include <math.h>
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint64_t s0 = 0x1234567890ABCDEFULL;
static uint64_t rnd(void) { s0 += 0x9E3779B97F4A7C15ULL; uint64_t z = s0; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; return z ^ (z >> 31); }

int main(int argc, char **argv) {
  double lam = atof(argv[1]); long W = atol(argv[2]); int nw = atoi(argv[3]);
  long P = 100000; char *c2 = calloc(P + 1, 1); long np = 0; long *pr = malloc((P + 1) * sizeof(long));
  for (long p = 2; p <= P; p++) { if (c2[p]) continue; pr[np++] = p; for (long m = p * p; m <= P; m += p) c2[m] = 1; }
  char *eta = malloc(W * nw); memset(eta, 1, W * nw);
  for (int w = 0; w < nw; w++) for (long i = 0; i < np; i++) { uint64_t q = (uint64_t)pr[i] * pr[i]; for (uint64_t m = rnd() % q; m < (uint64_t)W; m += q) eta[w * W + m] = 0; }
  double a = -2.0 - (lam < 0 ? -lam : 0) - 0.01, b = 2.0 + (lam > 0 ? lam : 0) + 0.01;
  enum { K = 1600 };
  for (int e = 4; e < argc; e++) {
    double E = atof(argv[e]);
    static double x[2 * K + 1], F[2 * K + 1];
    double smin = log(1e-7), sR = log(b - E), sL = log(E - a);
    x[2 * K] = E;
    for (int k = 0; k < K; k++) { double u = (k + 0.5) / K; x[k] = E + exp(smin + u * (sR - smin)); x[K + k] = E - exp(smin + u * (sL - smin)); }
#pragma omp parallel for schedule(dynamic, 4)
    for (int j0 = 0; j0 < 2 * K + 1; j0 += 16) {
      int m = j0 + 16 <= 2 * K + 1 ? 16 : 2 * K + 1 - j0; long neg[16] = {0};
      for (int w = 0; w < nw; w++) {
        double d[16]; for (int j = 0; j < 16; j++) d[j] = 1e300;
        for (long n = 0; n < W; n++) { double v = lam * eta[w * W + n]; for (int j = 0; j < m; j++) { d[j] = x[j0 + j] - v - 1.0 / d[j]; neg[j] += d[j] < 0; } }
      }
      for (int j = 0; j < m; j++) F[j0 + j] = 1.0 - (double)neg[j] / ((double)W * nw);
    }
    double NE = F[2 * K], I1 = 0, I2 = 0;
    for (int k = 0; k < K; k++) { I1 += (F[k] - NE) * (sR - smin) / K; I2 += (NE - F[K + k]) * (sL - smin) / K; }
    printf("E=%.4f  N(E)=%.6f  L(E) by Thouless = %.5f\n", E, NE, log(b - E) * (1 - NE) + log(E - a) * NE - I1 - I2);
    fflush(stdout);
  }
  return 0;
}
