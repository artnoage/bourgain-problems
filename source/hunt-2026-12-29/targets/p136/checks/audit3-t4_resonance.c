/* (g2) Test of Theorems 1 and 3 with explicit perturbations that have exact resonances.
 *
 * Full truncated equation in the scaled variable v = u/eps, |n| <= G, in the rotating frame a_n = e^{i n^2 t} v_n is
 * avoided: we integrate   i v_n' = n^2 v_n + eps^2 dT4/dvbar_n + eps^4 dF6/dvbar_n
 * by a 4th order (Yoshida) splitting:  linear part exactly, nonlinear part by RK4 substeps  (mode "full"),
 * or the averaged system  i w' = lambda eps^2 (2L - J_l) w_l + eps^4 dZ/dwbar_l   in slow time s = eps^4 t (mode "avg").
 *
 * F6 = sum over a list of resonant sextuples of  2 Re( c * v_{n1} v_{n2} v_{n3} conj(v_{m1} v_{m2} v_{m3}) ).
 *
 * usage: t4_resonance mode set eps S seed ndata ic
 *   mode: 0 averaged, 1 full
 *   set : 0  four modes  (1,1,4)|(0,3,3)
 *         1  six modes   (-3,1,2)|(-2,-1,3)  (translate of (0,4,5)|(1,2,6))
 *         2  all resonant non trivial sextuples with entries in [-G,G], random coefficients of modulus <= 1
 *   ic  : 0  random data on the resonance (sets 0,1) ; for set 2: all actions equal (all k with sum k = 0 are resonant)
 *         1  random data (no resonance imposed)
 * output: eps, max over data of  sup_{|s|<=S} |J(s)-J(0)|_1  and of the l2 norm.
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>

typedef double complex cd;
#define MAXM 32
#define MAXR 200000

static int G, D;               /* modes -G..G, D = 2G+1 */
static double lambda = 1.0, eps;
static int nres;
static int R[MAXR][6];         /* indices shifted by G */
static cd  Cf[MAXR];

static double rnd(void) { return drand48(); }

static void gradF(const cd *v, cd *g)
{   /* g = dF6/dvbar */
    for (int q = 0; q < nres; q++) {
        int *r = R[q];
        cd a = v[r[0]] * v[r[1]] * v[r[2]];
        cd b = v[r[3]] * v[r[4]] * v[r[5]];
        cd c = Cf[q];
        /* term c a conj(b) + conj(c) conj(a) b */
        cd ca = c * a, cb = conj(c) * b;
        g[r[3]] += ca * conj(v[r[4]] * v[r[5]]);
        g[r[4]] += ca * conj(v[r[3]] * v[r[5]]);
        g[r[5]] += ca * conj(v[r[3]] * v[r[4]]);
        g[r[0]] += cb * conj(v[r[1]] * v[r[2]]);
        g[r[1]] += cb * conj(v[r[0]] * v[r[2]]);
        g[r[2]] += cb * conj(v[r[0]] * v[r[1]]);
    }
}

static void gradT4(const cd *v, cd *g, double f)
{   /* f * dT4/dvbar_n = f*lambda * sum_{n1+n2-m=n} v_n1 v_n2 conj(v_m) */
    cd conv[2 * MAXM];
    for (int s = 0; s <= 2 * (D - 1); s++) conv[s] = 0;
    for (int a = 0; a < D; a++) for (int b = 0; b < D; b++) conv[a + b] += v[a] * v[b];
    for (int n = 0; n < D; n++) {
        cd t = 0;
        for (int m = 0; m < D; m++) t += conv[n + m] * conj(v[m]);
        g[n] += f * lambda * t;
    }
}

/* averaged: dw/ds = -i [ lambda eps^-2 (2L-J_l) w_l + dZ/dwbar_l ] ; common phase 2L dropped */
static void rhs_avg(const cd *w, cd *dw)
{
    cd g[MAXM];
    for (int l = 0; l < D; l++) { double J = creal(w[l] * conj(w[l])); g[l] = -lambda / (eps * eps) * J * w[l]; }
    gradF(w, g);
    for (int l = 0; l < D; l++) dw[l] = -I * g[l];
}
/* full nonlinear part in time t: dv/dt = -i[ eps^2 dT4 + eps^4 dF6 ] */
static void rhs_nl(const cd *v, cd *dv)
{
    cd g[MAXM];
    for (int l = 0; l < D; l++) g[l] = 0;
    gradF(v, g);
    for (int l = 0; l < D; l++) g[l] *= eps * eps * eps * eps;
    gradT4(v, g, eps * eps);
    for (int l = 0; l < D; l++) dv[l] = -I * g[l];
}
static void rk4(void (*f)(const cd *, cd *), cd *v, double h)
{
    cd k1[MAXM], k2[MAXM], k3[MAXM], k4[MAXM], t[MAXM];
    f(v, k1);
    for (int l = 0; l < D; l++) t[l] = v[l] + 0.5 * h * k1[l];
    f(t, k2);
    for (int l = 0; l < D; l++) t[l] = v[l] + 0.5 * h * k2[l];
    f(t, k3);
    for (int l = 0; l < D; l++) t[l] = v[l] + h * k3[l];
    f(t, k4);
    for (int l = 0; l < D; l++) v[l] += h / 6 * (k1[l] + 2 * k2[l] + 2 * k3[l] + k4[l]);
}
static void lin(cd *v, double h) { for (int l = 0; l < D; l++) { double n = l - G; v[l] *= cexp(-I * n * n * h); } }

static void find_resonances(int g)
{   /* all n,m in [-g,g]^3 sorted, sum and sum of squares equal, disjoint after cancellation -> k != 0; keep one of (n,m),(m,n) */
    nres = 0;
    int a[3], b[3];
    for (a[0] = -g; a[0] <= g; a[0]++) for (a[1] = a[0]; a[1] <= g; a[1]++) for (a[2] = a[1]; a[2] <= g; a[2]++)
    for (b[0] = -g; b[0] <= g; b[0]++) for (b[1] = b[0]; b[1] <= g; b[1]++) for (b[2] = b[1]; b[2] <= g; b[2]++) {
        if (a[0]+a[1]+a[2] != b[0]+b[1]+b[2]) continue;
        if (a[0]*a[0]+a[1]*a[1]+a[2]*a[2] != b[0]*b[0]+b[1]*b[1]+b[2]*b[2]) continue;
        if (a[0]==b[0] && a[1]==b[1] && a[2]==b[2]) continue;
        int lex = (a[0]!=b[0]) ? (a[0]<b[0]) : (a[1]!=b[1]) ? (a[1]<b[1]) : (a[2]<b[2]);
        if (!lex) continue;
        int *r = R[nres];
        for (int i = 0; i < 3; i++) { r[i] = a[i] + G; r[3+i] = b[i] + G; }
        Cf[nres] = rnd() * cexp(2 * M_PI * I * rnd());
        nres++;
    }
}

int main(int argc, char **argv)
{
    int mode = atoi(argv[1]), set = atoi(argv[2]);
    eps = atof(argv[3]); double S = atof(argv[4]); long seed = atol(argv[5]); int nd = atoi(argv[6]); int ic = atoi(argv[7]);
    G = (argc > 8) ? atoi(argv[8]) : 6; if (argc > 9) lambda = atof(argv[9]);
    D = 2 * G + 1;
    srand48(seed);
    if (set == 0) { nres = 1; int r[6] = {-1,-1,2,-2,1,1}; for (int i=0;i<6;i++) R[0][i]=r[i]+G; Cf[0]=1.0; }
    if (set == 1) { nres = 1; int r[6] = {-3,1,2,-2,-1,3}; for (int i=0;i<6;i++) R[0][i]=r[i]+G; Cf[0]=1.0; }
    if (set == 2) { int g = (argc > 10) ? atoi(argv[10]) : G; find_resonances(g); }
    double mx1 = 0, mx2 = 0, speed = 0, enerr = 0;
    for (int d = 0; d < nd; d++) {
        cd v[MAXM]; double J[MAXM], J0[MAXM];
        for (;;) {
            for (int l = 0; l < D; l++) {
                int n = l - G; double w = 1.0 + n * n;
                J[l] = rnd() / w;
            }
            if (set == 0 && ic == 0) { /* 2J_{-1} + J_2 = J_{-2} + 2 J_1 */
                J[-2+G] = 2 * J[-1+G] + J[2+G] - 2 * J[1+G];
                if (J[-2+G] <= 0.02) continue;
            }
            if (set == 1 && ic == 0) { /* J_{-3}+J_1+J_2 = J_{-2}+J_{-1}+J_3 */
                J[-3+G] = J[-2+G] + J[-1+G] + J[3+G] - J[1+G] - J[2+G];
                if (J[-3+G] <= 0.01) continue;
            }
            if (set == 2 && ic == 0) { for (int l = 0; l < D; l++) J[l] = 1.0; }
            double s = 0; for (int l = 0; l < D; l++) { int n = l-G; s += (1.0+n*n) * J[l]; }
            for (int l = 0; l < D; l++) J[l] /= s;      /* ||v||_1 = 1 */
            break;
        }
        for (int l = 0; l < D; l++) v[l] = sqrt(J[l]) * cexp(2 * M_PI * I * rnd());
        for (int l = 0; l < D; l++) J0[l] = creal(v[l]*conj(v[l]));
        if (mode == 0) {
            double h = 0.02 * eps * eps; if (h > 0.01) h = 0.01;
            long N = (long)ceil(S / h); h = S / N;
            for (long i = 0; i < N; i++) {
                rk4(rhs_avg, v, h);
                double a1 = 0, a2 = 0;
                for (int l = 0; l < D; l++) { double dd = creal(v[l]*conj(v[l])) - J0[l]; a1 += fabs(dd); a2 += dd*dd; }
                if (i == 0) { double sp = a1 / h; if (sp > speed) speed = sp; }
                if (a1 > mx1) mx1 = a1; if (sqrt(a2) > mx2) mx2 = sqrt(a2);
            }
            double L=0,L0=0; for (int l=0;l<D;l++){L+=creal(v[l]*conj(v[l]));L0+=J0[l];} if (fabs(L-L0)>enerr) enerr=fabs(L-L0);
        } else {
            double T = S / (eps*eps*eps*eps);
            double h = 0.02; long N = (long)ceil(T / h); h = T / N;
            /* 4th order Yoshida composition of Strang splitting */
            double c = cbrt(2.0), w1 = 1/(2-c), w0 = -c/(2-c);
            double ws[3] = {w1, w0, w1};
            for (long i = 0; i < N; i++) {
                for (int q = 0; q < 3; q++) { lin(v, 0.5*ws[q]*h); rk4(rhs_nl, v, ws[q]*h); lin(v, 0.5*ws[q]*h); }
                double a1 = 0, a2 = 0;
                for (int l = 0; l < D; l++) { double dd = creal(v[l]*conj(v[l])) - J0[l]; a1 += fabs(dd); a2 += dd*dd; }
                if (a1 > mx1) mx1 = a1; if (sqrt(a2) > mx2) mx2 = sqrt(a2);
            }
            double L=0,L0=0; for (int l=0;l<D;l++){L+=creal(v[l]*conj(v[l]));L0+=J0[l];} if (fabs(L-L0)>enerr) enerr=fabs(L-L0);
        }
    }
    printf("mode %d set %d ic %d G %d nres %d eps %.5f S %.1f  max|dJ|_1 = %.5f (/eps = %.4f)  max|dJ|_2 = %.5f  init speed dJ/ds = %.3f  massErr %.1e\n",
           mode, set, ic, G, nres, eps, S, mx1, mx1/eps, mx2, speed, enerr);
    return 0;
}
