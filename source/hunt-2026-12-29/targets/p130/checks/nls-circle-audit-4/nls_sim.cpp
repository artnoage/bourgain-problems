// Galerkin system of i u_t = -u_xx + (b|u|^2 + f2|u|^4) u, modes |n|<=N. RK4 in the interaction picture. Illustration only.
// usage: nls_sim N M A b f2 T dt seed data(0 random / 1 on the resonance / 2 far from it; 1, 2 for M=0)
#include <complex>
#include <vector>
#include <random>
#include <cstdio>
#include <cstdlib>
#include <cmath>
using namespace std;
typedef complex<double> cd;
int N, G; double b, f2;
vector<cd> E;                       // E[n+N][x]
void nonlin(const vector<cd>& u, vector<cd>& out) {
    int K = 2 * N + 1;
    static vector<cd> ux; ux.assign(G, 0);
    for (int n = 0; n < K; n++) for (int x = 0; x < G; x++) ux[x] += u[n] * E[n * G + x];
    for (int x = 0; x < G; x++) { double r = norm(ux[x]); ux[x] *= (b * r + f2 * r * r); }
    for (int n = 0; n < K; n++) { cd s = 0; for (int x = 0; x < G; x++) s += ux[x] * conj(E[n * G + x]); out[n] = s / (double)G; }
}
int main(int c, char** v) {
    N = atoi(v[1]); double M = atof(v[2]), A = atof(v[3]); b = atof(v[4]); f2 = atof(v[5]);
    double T = atof(v[6]), dt = atof(v[7]); int seed = atoi(v[8]), reso = atoi(v[9]);
    G = 6 * N + 2; int K = 2 * N + 1;
    E.resize(K * G);
    for (int n = 0; n < K; n++) for (int x = 0; x < G; x++) E[n * G + x] = polar(1.0, 2 * M_PI * (((n - N) * x) % G) / G);
    mt19937_64 g(seed); uniform_real_distribution<double> U(0, 1);
    vector<double> I(K), th(K);
    for (int n = 0; n < K; n++) { double w = max(1, abs(n - N)); I[n] = A * pow(w, -M) * (0.5 + 0.5 * U(g)); th[n] = 2 * M_PI * U(g); }
    auto id = [&](int n) { return n + N; };
    if (reso == 2) {   // same index k, but data with 0.6 A <= |k.I| <= 0.9 A (far from this resonance)
        for (;;) {
            for (int n = 0; n < K; n++) I[n] = A * (0.5 + 0.5 * U(g));
            double kI = fabs(2 * I[id(1)] + I[id(-2)] - 2 * I[id(-1)] - I[id(2)]) / A;
            if (kI >= 0.6 && kI <= 0.9) break;
        }
    }
    if (reso == 1) {   // index k = 2e_1 + e_{-2} - 2e_{-1} - e_2 :  put the data on k.omega = 0 to leading order
        I[id(1)] = I[id(-1)] + 0.5 * (I[id(2)] - I[id(-2)]);
        // stable or unstable point of the resonant term depends on the sign; choose the phase k.theta = pi/2 (maximal force)
        double ph = 2 * th[id(1)] + th[id(-2)] - 2 * th[id(-1)];
        th[id(2)] = ph - M_PI / 2;
    }
    vector<cd> u(K), k1(K), k2(K), k3(K), k4(K), w(K), nl(K), h(K), f(K);
    for (int n = 0; n < K; n++) { u[n] = polar(sqrt(I[n]), -th[n]); double L = (n - N) * (n - N); h[n] = polar(1.0, -L * dt / 2); f[n] = h[n] * h[n]; }
    vector<double> mx(K, 0);
    long steps = (long)(T / dt); const cd mi(0, -1);
    for (long s = 1; s <= steps; s++) {
        nonlin(u, nl); for (int n = 0; n < K; n++) { k1[n] = mi * nl[n]; w[n] = h[n] * (u[n] + dt / 2 * k1[n]); }
        nonlin(w, nl); for (int n = 0; n < K; n++) { k2[n] = mi * nl[n]; w[n] = h[n] * u[n] + dt / 2 * k2[n]; }
        nonlin(w, nl); for (int n = 0; n < K; n++) { k3[n] = mi * nl[n]; w[n] = f[n] * u[n] + dt * h[n] * k3[n]; }
        nonlin(w, nl); for (int n = 0; n < K; n++) { k4[n] = mi * nl[n]; }
        for (int n = 0; n < K; n++) u[n] = f[n] * u[n] + dt / 6 * (f[n] * k1[n] + 2.0 * h[n] * (k2[n] + k3[n]) + k4[n]);
        if (s % 7 == 0) for (int n = 0; n < K; n++) mx[n] = max(mx[n], fabs(norm(u[n]) / I[n] - 1));
    }
    double m0 = 0, m1 = 0; for (int n = 0; n < K; n++) { m0 += I[n]; m1 += norm(u[n]); }
    double mm = 0; for (int n = 0; n < K; n++) mm = max(mm, mx[n]);
    printf("N=%d M=%g A=%g f2=%g T=%g seed=%d res=%d  max_n max_t rel.dev=%.3e (/A=%.2f, /sqrtA=%.3f)  mass err %.1e | per |n|:", N, M, A, f2, T, seed, reso, mm, mm / A, mm / sqrt(A), m1 / m0 - 1);
    for (int n = 0; n <= N; n++) printf(" %.1e", max(mx[id(n)], mx[id(-n)]) / A);
    printf("\n");
}
