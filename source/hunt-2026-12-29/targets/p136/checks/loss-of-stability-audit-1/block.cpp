// Own right-hand side of system (1) for one block, written in the ORIGINAL variables z_n of the text:
//   z_n' = -i(lam_n + a_n|z_n|^2) z_n + eps X_n(z),   X_n = -i dF/d conj(z_n),
//   F(z) = P sum_i |<(n^s z_n),c_i>/r^2|^D Im[e^{i th_i} z_1].
// Index 0 is mode 1, indices 1..m are the clock modes.
#include <cmath>
#include <vector>
#include <omp.h>
extern "C" {
void rhs(int m, int M, int d, const double* z, const double* lam, const double* a, const double* w,
         const double* cr, const double* ci, const double* ct, const double* st, double epsP, double r2,
         double* out, double* Fout) {
  std::vector<double> ur(m), ui(m), sr(m, 0.0), si(m, 0.0);
  for (int n = 0; n < m; n++) { ur[n] = w[n]*z[2*n+2]; ui[n] = w[n]*z[2*n+3]; }
  const double y0 = z[0], y1 = z[1];
  double kr = 0, ki = 0, FF = 0;
  #pragma omp parallel if (M*m > 60000)
  {
    std::vector<double> lr(m, 0.0), li(m, 0.0); double kkr = 0, kki = 0, f = 0;
    #pragma omp for schedule(static)
    for (int i = 0; i < M; i++) {
      const double *a1 = cr + (long)i*m, *b1 = ci + (long)i*m;
      double qr = 0, qi = 0;
      #pragma omp simd reduction(+:qr,qi)
      for (int n = 0; n < m; n++) { qr += ur[n]*a1[n] + ui[n]*b1[n]; qi += ui[n]*a1[n] - ur[n]*b1[n]; }
      qr /= r2; qi /= r2;
      double q2 = qr*qr + qi*qi, p = 1; for (int j = 0; j < d-1; j++) p *= q2;   // p = |q|^{D-2}
      double S = st[i]*y0 + ct[i]*y1;                                              // Im[e^{i th} y]
      double pD = p*q2; kkr += pD*ct[i]; kki -= pD*st[i]; f += pD*S;
      double gr = p*qr*S, gi = p*qi*S;
      if (std::fabs(gr) + std::fabs(gi) > 1e-40)
        #pragma omp simd
        for (int n = 0; n < m; n++) { lr[n] += gr*a1[n] - gi*b1[n]; li[n] += gr*b1[n] + gi*a1[n]; }
    }
    #pragma omp critical
    { kr += kkr; ki += kki; FF += f; for (int n = 0; n < m; n++) { sr[n] += lr[n]; si[n] += li[n]; } }
  }
  double om = lam[0] + a[0]*(y0*y0 + y1*y1);
  out[0] = om*y1 + 0.5*epsP*kr; out[1] = -om*y0 + 0.5*epsP*ki;
  for (int n = 0; n < m; n++) {
    double x = z[2*n+2], v = z[2*n+3], o = lam[n+1] + a[n+1]*(x*x + v*v), g = epsP*d*w[n]/r2;
    out[2*n+2] =  o*v + g*si[n];      // -i*(sr+i si) = si - i sr
    out[2*n+3] = -o*x - g*sr[n];
  }
  *Fout = epsP*FF;
}
}
