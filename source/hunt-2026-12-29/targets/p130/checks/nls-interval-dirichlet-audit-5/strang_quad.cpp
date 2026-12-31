// Illustration: i u_t = -u_xx + (b|u|^2 + f2|u|^4)u, Dirichlet on (0,pi), sine collocation on n points, Strang splitting (symplectic, mass exact).
// |q_1|^2 = A, the resonant quadruple 3,11,7,9 (9+121 = 49+81) has actions r A^2 z_j, all other modes 0 at t=0.
// Output: max_t | |q_j|^2/|q_j(0)|^2 - 1 | for j = 1,3,11,7,9 and the number of turns of the resonant angle.
// usage: strang_quad n A b f2 r Tfac dt seed low    (low=1: with mode 1;  low=0: |q_1|^2 = 0)
#include <complex>
#include <vector>
#include <random>
#include <cstdio>
#include <cstdlib>
#include <cmath>
using namespace std; typedef complex<double> cd;
int main(int c, char** v) {
  const int n = atoi(v[1]); double A = atof(v[2]), b = atof(v[3]), f2 = atof(v[4]), r = atof(v[5]), T = atof(v[6]) / (A * A), dt = atof(v[7]); int seed = atoi(v[8]); int low = atoi(v[9]);
  vector<vector<double>> S(n, vector<double>(n));
  for (int j = 0; j < n; j++) for (int x = 0; x < n; x++) S[j][x] = sqrt(2.0 / n) * sin((j + 1) * M_PI * (x + 0.5) / n) * (j == n - 1 ? sqrt(0.5) : 1.0);   // orthogonal matrix
  double sc = sqrt((double)n);                                     // grid value u(x) = sc * sum S q
  mt19937_64 g(seed); uniform_real_distribution<double> U(0, 1);
  vector<double> qr(n, 0), qi(n, 0), I(n, 0), mx(n, 0), co(n), si(n), ur(n), ui(n);
  for (int j = 0; j < 12; j++) { double z = U(g), th = 2 * M_PI * U(g); int J = j + 1;
    I[j] = J == 1 ? A * low : (J == 3 || J == 7 || J == 9 || J == 11) ? r * A * A * (0.5 + 0.5 * z) : 0; qr[j] = sqrt(I[j]) * cos(th); qi[j] = -sqrt(I[j]) * sin(th); }
  for (int j = 0; j < n; j++) { double w = (j + 1.) * (j + 1.) * dt / 2; co[j] = cos(w); si[j] = sin(w); }
  long steps = (long)(T / dt); double ph0 = 0, turns = 0;
  auto ang = [&]() { cd p = cd(qr[2], qi[2]) * cd(qr[10], qi[10]) * conj(cd(qr[6], qi[6])) * conj(cd(qr[8], qi[8])); return arg(p); };
  ph0 = ang(); double last = ph0;
  for (long s = 1; s <= steps; s++) {
    for (int j = 0; j < n; j++) { double a = qr[j], d = qi[j]; qr[j] = a * co[j] + d * si[j]; qi[j] = d * co[j] - a * si[j]; }
    for (int x = 0; x < n; x++) ur[x] = ui[x] = 0;
    for (int j = 0; j < n; j++) { double a = qr[j], d = qi[j]; const double* Sj = &S[j][0]; for (int x = 0; x < n; x++) { ur[x] += a * Sj[x]; ui[x] += d * Sj[x]; } }
    for (int x = 0; x < n; x++) { double y = (ur[x] * ur[x] + ui[x] * ui[x]) * n; double w = (b + f2 * y) * y * dt; double C = cos(w), Z = sin(w); double a = ur[x], d = ui[x]; ur[x] = a * C + d * Z; ui[x] = d * C - a * Z; }
    for (int j = 0; j < n; j++) { const double* Sj = &S[j][0]; double a = 0, d = 0; for (int x = 0; x < n; x++) { a += ur[x] * Sj[x]; d += ui[x] * Sj[x]; } qr[j] = a; qi[j] = d; }
    for (int j = 0; j < n; j++) { double a = qr[j], d = qi[j]; qr[j] = a * co[j] + d * si[j]; qi[j] = d * co[j] - a * si[j]; }
    if (s % 11 == 0) for (int j = 0; j < 11; j++) if (I[j] > 0) { double e = fabs((qr[j] * qr[j] + qi[j] * qi[j]) / I[j] - 1); if (e > mx[j]) mx[j] = e; }
    if (s % 200 == 0) { double p = ang(); double d = p - last; while (d > M_PI) d -= 2 * M_PI; while (d < -M_PI) d += 2 * M_PI; turns += d; last = p; }
  }
  double m0 = 0, m1 = 0; for (int j = 0; j < n; j++) { m0 += I[j]; m1 += qr[j] * qr[j] + qi[j] * qi[j]; }
  printf("n=%d A=%g b=%g f2=%g r=%g T=%.3g dt=%g seed=%d low=%d: max rel dev (1; 3,11,7,9) = %.4f; %.4f %.4f %.4f %.4f | mean velocity of the angle / A^2 = %.5f | mass err %.0e\n",
    n, A, b, f2, r, T, dt, seed, low, mx[0], mx[2], mx[10], mx[6], mx[8], -turns / T / (A * A), m1 / m0 - 1);
  (void)sc;
}
