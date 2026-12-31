#include <random>
#include <cstdio>
#include <cstdlib>
#include <cmath>
int main(int c, char** v) { int N = atoi(v[1]), seed = atoi(v[2]); std::mt19937_64 g(seed); std::uniform_real_distribution<double> U(0, 1);
  for (int j = 1; j <= N; j++) { double r = U(g), th = 2 * M_PI * U(g); if (j == 3 || j == 11 || j == 7 || j == 9) printf("%d %.15g %.15g\n", j, 0.5 + 0.5 * r, th); } }
