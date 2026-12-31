// Size of E|G_[1,n](j,j;x+i eta)| * eta^(1/4) (Lemma 5) for sites near the end of a box, by Monte Carlo.
#include <cstdio>
#include <cstdlib>
#include <complex>
#include <random>
#include <vector>
using namespace std; typedef complex<double> cd;
int main(int argc, char** argv) {
  double lam = atof(argv[1]), x = atof(argv[2]); int S = atoi(argv[3]); mt19937_64 rng(5);
  int js[5] = {1, 2, 5, 20, 100};
  for (double eta = 1e-1; eta > 1e-9; eta *= 1e-2) {
    int n = 100 + (int)(400 * log(1 / eta) * 0.1 / (lam) ); double m[5] = {0, 0, 0, 0, 0}; cd z(x, eta);
    vector<int> V(n + 1);
    for (int s = 0; s < S; s++) {
      for (int i = 1; i <= n; i++) V[i] = (rng() >> 33 & 1) ? 1 : -1;
      vector<cd> R(102); cd g = 0;                    // g = G_[i,n](i,i)
      for (int i = n; i >= 1; i--) { if (i <= 100) R[i] = g; g = 1.0 / (lam * V[i] - z - g); }
      cd l = 0; int k = 0;
      for (int i = 1; i <= 100; i++) { cd G = 1.0 / (lam * V[i] - z - l - R[i]); if (k < 5 && i == js[k]) m[k++] += abs(G); l = 1.0 / (lam * V[i] - z - l); }
    }
    printf("lam=%g x=%g eta=%.0e n=%d  E|G| eta^(1/4) at j=1,2,5,20,100:", lam, x, eta, n);
    for (int k = 0; k < 5; k++) printf(" %.4f", m[k] / S * pow(eta, 0.25)); printf("\n");
  }
}
