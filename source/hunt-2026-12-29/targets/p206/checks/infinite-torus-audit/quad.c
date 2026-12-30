#include <math.h>
#include <stdlib.h>
/* all a<b<c<d=a^b^c with |x_a+x_b+x_c+x_d|<=tol, all |x|<=M ; returns the number, fills out (4 ints each) up to cap */
long quads(const double *x, int N, double M, double tol, int *out, long cap) {
    long cnt = 0;
#pragma omp parallel for schedule(dynamic, 8) reduction(+ : cnt)
    for (int a = 0; a < N; a++) {
        if (!(fabs(x[a]) <= M)) continue;
        for (int b = a + 1; b < N; b++) {
            if (!(fabs(x[b]) <= M)) continue;
            int h = a ^ b; double t = x[a] + x[b];
            for (int c = b + 1; c < N; c++) {
                int d = c ^ h; if (d <= c) continue;
                double s = t + x[c] + x[d];
                if (fabs(s) <= tol && fabs(x[c]) <= M && fabs(x[d]) <= M) {
                    long k;
#pragma omp atomic capture
                    k = out[4 * cap]++;
                    if (k < cap) { out[4 * k] = a; out[4 * k + 1] = b; out[4 * k + 2] = c; out[4 * k + 3] = d; }
                    cnt++;
                }
            }
        }
    }
    return cnt;
}
