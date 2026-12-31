// i u_t = -u_xx + (b|u|^2 + f2|u|^4)u on (0,pi), Dirichlet, u = sqrt2 sum_{j<=N} q_j sin jx, Galerkin system.  RK4 in the interaction
// picture.  Illustration only.   usage: dirichlet_sim mode N M A b f2 Tfac dt seed
// mode 0: |q_j|^2 = A j^-M z_j^2, z_j^2 uniform in [1/2,1] (as in Theorem 1, but M is small)
// mode 1: |q_1|^2 = A, modes 3,11,7,9 have the action M*A^2 (parameter M), all other modes 0   (3^2+11^2 = 7^2+9^2)
#include <complex>
#include <vector>
#include <random>
#include <cstdio>
#include <cstdlib>
#include <cmath>
using namespace std;
typedef complex<double> cd;
static int N, n; static double b, f2; static double S[64][256];
static void nonlin(const cd* q, cd* out) {
    static double ur[256], ui[256];
    for (int x = 0; x < n; x++) ur[x] = ui[x] = 0;
    for (int j = 0; j < N; j++) { double a = q[j].real(), c = q[j].imag(); for (int x = 0; x < n; x++) { ur[x] += a * S[j][x]; ui[x] += c * S[j][x]; } }
    for (int x = 0; x < n; x++) { double r = ur[x] * ur[x] + ui[x] * ui[x]; double w = (b + f2 * r) * r / n; ur[x] *= w; ui[x] *= w; }
    for (int j = 0; j < N; j++) { double a = 0, c = 0; for (int x = 0; x < n; x++) { a += ur[x] * S[j][x]; c += ui[x] * S[j][x]; } out[j] = cd(c, -a); }  // times -i
}
int main(int c, char** v) {
    int mode = atoi(v[1]); N = atoi(v[2]); double M = atof(v[3]), A = atof(v[4]); b = atof(v[5]); f2 = atof(v[6]);
    double T = atof(v[7]) / (A * A), dt = atof(v[8]); int seed = atoi(v[9]);
    n = 3 * N + 1;
    for (int j = 0; j < N; j++) for (int x = 0; x < n; x++) S[j][x] = sqrt(2.) * sin((j + 1) * M_PI * (x + 0.5) / n);
    mt19937_64 g(seed); uniform_real_distribution<double> U(0, 1);
    vector<cd> u(N), k1(N), k2(N), k3(N), k4(N), w(N), h(N), f(N); vector<double> I(N), mx(N, 0);
    for (int j = 0; j < N; j++) {
        double r = U(g), th = 2 * M_PI * U(g);
        if (mode == 0) I[j] = A * pow(j + 1, -M) * (0.5 + 0.5 * r);
        else { int J = j + 1; I[j] = J == 1 ? A : (J == 3 || J == 7 || J == 9 || J == 11) ? M * A * A * (0.5 + 0.5 * r) : 0; }
        u[j] = polar(sqrt(I[j]), -th); double L = (j + 1.) * (j + 1.); h[j] = polar(1.0, -L * dt / 2); f[j] = h[j] * h[j];
    }
    long steps = (long)(T / dt);
    for (long s = 1; s <= steps; s++) {
        nonlin(&u[0], &k1[0]); for (int j = 0; j < N; j++) w[j] = h[j] * (u[j] + dt / 2 * k1[j]);
        nonlin(&w[0], &k2[0]); for (int j = 0; j < N; j++) w[j] = h[j] * u[j] + dt / 2 * k2[j];
        nonlin(&w[0], &k3[0]); for (int j = 0; j < N; j++) w[j] = f[j] * u[j] + dt * h[j] * k3[j];
        nonlin(&w[0], &k4[0]);
        for (int j = 0; j < N; j++) u[j] = f[j] * u[j] + dt / 6 * (f[j] * k1[j] + 2.0 * h[j] * (k2[j] + k3[j]) + k4[j]);
        if (s % 7 == 0) for (int j = 0; j < N; j++) if (I[j] > 0) mx[j] = max(mx[j], fabs(norm(u[j]) / I[j] - 1));
    }
    double m0 = 0, m1 = 0, mm = 0; for (int j = 0; j < N; j++) { m0 += I[j]; m1 += norm(u[j]); mm = max(mm, mx[j]); }
    printf("mode %d N=%d M=%g A=%g b=%g f2=%g T=%.3g dt=%g seed=%d: max_j max_t rel.dev = %.3e (/A = %.2f, /sqrtA = %.3f) mass err %.0e | per j /A:", mode, N, M, A, b, f2, T, dt, seed, mm, mm / A, mm / sqrt(A), m1 / m0 - 1);
    for (int j = 0; j < N; j++) printf(" %.2g", mx[j] / A);
    printf("\n");
}
