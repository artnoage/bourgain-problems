// Exact test of the combinatorial core of Proposition 7.2 in the model case of windows of constant length W:
// Lambda is a subset of Z such that on every window [t,t+W), t >= 0, 1_Lambda is a sum of at most L functions +-1_D (D = residue class or point).
// d = such a sum for the first window.  z(W) = largest number of j in a later window with 1_Lambda(j) != d(j), over all d and all Lambda.
// Proposition 7.2 says (for constant omega) that z(W) stays bounded for W -> infinity.  Moduli > W-1 are not used in d (each of them
// changes the count by at most 1).  Search: all reachable states (phase of d, pattern of Lambda in the window), breadth first.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned u32;
struct Coset { int q, r; };                       // q = 0: point r;  q > 0: r + qZ;  q = -1: empty
int main(int argc, char** argv) {
  int L = atoi(argv[1]);
  for (int a = 2; a < argc; a++) {
    int W = atoi(argv[a]); vector<Coset> C{{-1, 0}};
    for (int i = 0; i < W; i++) C.push_back({0, i});
    for (int q = 1; q < W; q++) for (int r = 0; r < q; r++) C.push_back({q, r});
    int n = C.size(); auto in = [&](const Coset& c, long j) { return c.q < 0 ? 0 : c.q == 0 ? int(j == c.r) : int(j % c.q == c.r); };
    vector<vector<int>> D;                        // signed tuples: +-(index)
    vector<int> idx(1u << W, -1); vector<u32> pat; vector<array<int, 4>> ds;   // i1,s1,i2,s2
    for (int i = 0; i < n; i++) for (int s1 = -1; s1 <= 1; s1 += 2) {
      if (i == 0 && s1 < 0) continue;
      for (int j = 0; j <= (L >= 2 ? i : 0); j++) for (int s2 = -1; s2 <= 1; s2 += 2) {
        if (j == 0 && s2 < 0) continue; if (i == j && s1 != s2) continue;
        u32 m = 0; bool ok = true;
        for (int x = 0; x < W && ok; x++) { int v = s1*in(C[i], x)+s2*in(C[j], x); if (v == 1) m |= 1u << x; else if (v) ok = false; }
        if (!ok) continue; ds.push_back({i, s1, j, s2}); if (idx[m] < 0) { idx[m] = pat.size(); pat.push_back(m); }
      } }
    int P = pat.size(); vector<array<int, 2>> nx(P);
    for (int i = 0; i < P; i++) for (int b = 0; b < 2; b++) nx[i][b] = idx[(pat[i] >> 1) | (u32(b) << (W-1))];
    int best = 0; array<int, 4> bd{}; u32 bp = 0; long states = 0;
    #pragma omp parallel for schedule(dynamic, 16) reduction(+:states)
    for (size_t e = 0; e < ds.size(); e++) {
      auto [i, s1, j, s2] = ds[e]; int q1 = max(1, C[i].q), q2 = max(1, C[j].q); int l = q1/__gcd(q1, q2)*q2, T = W+l;
      vector<u32> one(T), bad(T);
      for (int t = 0; t < T; t++) for (int x = 0; x < W; x++) { int v = s1*in(C[i], t+x)+s2*in(C[j], t+x); if (v == 1) one[t] |= 1u << x; else if (v) bad[t] |= 1u << x; }
      vector<bool> seen((size_t)T*P); vector<pair<int, int>> st{{0, idx[one[0]]}}; seen[idx[one[0]]] = true; int mx = 0; u32 mp = 0;
      while (!st.empty()) {
        auto [t, p] = st.back(); st.pop_back(); states++; int c = __builtin_popcount((pat[p]^one[t])|bad[t]); if (c > mx) mx = c, mp = pat[p];
        int t2 = t+1 < T ? t+1 : W;
        for (int b = 0; b < 2; b++) { int p2 = nx[p][b]; if (p2 >= 0 && !seen[(size_t)t2*P+p2]) { seen[(size_t)t2*P+p2] = true; st.push_back({t2, p2}); } }
      }
      #pragma omp critical
      if (mx > best) { best = mx; bd = ds[e]; bp = mp; }
    }
    string s; for (int x = 0; x < W; x++) s += (bp >> x & 1) ? '1' : '0';
    printf("L=%d W=%2d: %6d patterns, %7zu sums d, %11ld states;  z(W) = %d   (d: %+d*(%d mod %d) %+d*(%d mod %d); Lambda in the window: %s)\n", L, W, P, ds.size(), states, best,
      bd[1], C[bd[0]].r, C[bd[0]].q, bd[3], C[bd[2]].r, C[bd[2]].q, s.c_str()); fflush(stdout);
  }
}
