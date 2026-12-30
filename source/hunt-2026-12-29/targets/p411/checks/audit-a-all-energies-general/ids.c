// Sturm counting for the integrated density of states, averaged over nph starting phases.
// v(x) = 2 Re(c1 e^{2 pi i x}) + 2 Re(c2 e^{4 pi i x});  gcc -O3 -march=native -shared -fPIC -o ids.so ids.c -lm -fopenmp
#include <math.h>
#include <stdlib.h>
#include <omp.h>
#define W 8
void ids(const double *e, int ne, double c1r, double c1i, double c2r, double c2i, double om, long N, int nph, double *out)
{
#pragma omp parallel for schedule(dynamic)
    for (int k = 0; k < ne; k++) {
        double tot = 0;
        for (int p = 0; p < nph; p += W) {
            double cr[W], ci[W], t[W];
            long cnt[W];
            for (int q = 0; q < W; q++) {
                double x = fmod((p + q + 0.37) * 0.7548776662466927, 1.0);
                cr[q] = cos(2 * M_PI * x);
                ci[q] = sin(2 * M_PI * x);
                t[q] = INFINITY;
                cnt[q] = 0;
            }
            double sr = cos(2 * M_PI * om), si = sin(2 * M_PI * om);
            for (long n = 0; n < N; n++) {
                for (int q = 0; q < W; q++) {
                    double c = cr[q], s = ci[q];
                    double c2 = c * c - s * s, s2 = 2 * c * s;
                    double v = 2 * (c1r * c - c1i * s) + 2 * (c2r * c2 - c2i * s2);
                    // number of eigenvalues < e  = number of negative pivots of h-e
                    t[q] = v - e[k] - 1.0 / t[q];
                    cnt[q] += (t[q] < 0);
                    cr[q] = c * sr - s * si;
                    ci[q] = c * si + s * sr;
                }
                if ((n & 1023) == 1023)
                    for (int q = 0; q < W; q++) {
                        double r = 1.5 - 0.5 * (cr[q] * cr[q] + ci[q] * ci[q]);
                        cr[q] *= r;
                        ci[q] *= r;
                    }
            }
            for (int q = 0; q < W; q++) tot += (double)cnt[q] / N;
        }
        out[k] = tot / nph;
    }
}
