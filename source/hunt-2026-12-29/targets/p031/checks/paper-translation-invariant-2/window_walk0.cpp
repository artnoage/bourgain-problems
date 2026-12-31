// Case d = 0 of the combinatorial core of Proposition 7.2 (constant window length W <= 64):  1_Lambda = 0 on the first window, and on every
// later window [t,t+W) a sum of at most L functions +-1_D (D = residue class or point, i.e. any progression in the window).
// z0(W) = largest number of points of Lambda in a later window.  Exact: all patterns are listed, then breadth first search from the empty one.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long u64;
int main(int argc, char** argv) {
  int L = atoi(argv[1]);
  for (int a = 2; a < argc; a++) {
    int W = atoi(argv[a]); set<u64> S{0};
    for (int i = 0; i < W; i++) S.insert(1ull << i);
    for (int q = 1; q < W; q++) for (int r = 0; r < q; r++) { u64 m = 0; for (int x = r; x < W; x += q) m |= 1ull << x; S.insert(m); }
    vector<u64> C(S.begin(), S.end()); int n = C.size(); vector<vector<u64>> loc(omp_get_max_threads());
    auto flush = [&](vector<u64>& v) { sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end()); };
    #pragma omp parallel for schedule(dynamic, 4)
    for (int i = 0; i < n; i++) {
      auto& v = loc[omp_get_thread_num()]; u64 A = C[i]; v.push_back(A); size_t lim = 1u << 25;
      for (int j = 0; L >= 2 && j < n; j++) { u64 B = C[j];
        if (!(A & B)) v.push_back(A | B);
        if (!(B & ~A)) v.push_back(A & ~B);
        if (L >= 3) for (int k = 0; k < n; k++) { u64 D = C[k];
          if (k <= j && j <= i && !(A & B) && !((A | B) & D)) v.push_back(A | B | D);           // + + +
          if (j <= i && !((A & B) & ~D) && !(D & ~(A | B))) v.push_back((A ^ B ^ D));            // + + - : value 1 iff odd number (checked: values in {0,1})
          if (k <= j && !(B & D) && !((B | D) & ~A)) v.push_back(A & ~(B | D));                  // + - -
          if (v.size() > lim) { flush(v); lim = max<size_t>(1u << 25, 2*v.size()); }
        } }
    }
    vector<u64> P; for (auto& v : loc) { flush(v); P.insert(P.end(), v.begin(), v.end()); vector<u64>().swap(v); } flush(P);
    vector<char> seen(P.size(), 0); auto find = [&](u64 p) { auto it = lower_bound(P.begin(), P.end(), p); return it != P.end() && *it == p ? long(it-P.begin()) : -1L; };
    vector<long> fr{0}; seen[0] = 1; size_t reached = 1; int z0 = 0; u64 w = 0, full = W == 64 ? ~0ull : (1ull << W)-1;
    while (!fr.empty()) { vector<long> nf; for (long i : fr) for (u64 b = 0; b < 2; b++) { long k = find(((P[i] >> 1) | (b << (W-1))) & full);
        if (k >= 0 && !seen[k]) { seen[k] = 1; reached++; nf.push_back(k); int c = __builtin_popcountll(P[k]); if (c > z0) z0 = c, w = P[k]; } } fr.swap(nf); }
    string s; for (int x = 0; x < W; x++) s += (w >> x & 1) ? '1' : '0';
    printf("L=%d W=%2d: %9zu patterns, %9zu reachable from the empty one;  z0(W) = %2d   %s\n", L, W, P.size(), reached, z0, s.c_str()); fflush(stdout);
  }
}
