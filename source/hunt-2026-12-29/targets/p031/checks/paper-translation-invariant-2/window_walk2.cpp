// L = 2, constant window length W <= 64: the combinatorial core of Proposition 7.2 for ALL sums d (see window_walk.cpp), with a faster exact method.
// P = all window patterns; R = patterns reachable from the empty one; Q = patterns that can reach the empty one.  The empty pattern has a loop, so
// from a start in Q every pattern of R is reached at all late times.  zp(W) = largest number of j in a later window with 1_Lambda(j) != dper(j), where
// dper = d without its single points; so |z(W) - zp(W)| <= 2.   free: starts in Q;   rigid: starts not in Q (Lambda can never become empty).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long u64;
int main(int argc, char** argv) {
  for (int a = 1; a < argc; a++) {
    int W = atoi(argv[a]); u64 full = W == 64 ? ~0ull : (1ull << W)-1; vector<vector<u64>> M(W);      // M[q][r], q >= 1;  M[0][r] = points
    for (int r = 0; r < W; r++) M[0].push_back(1ull << r);
    for (int q = 1; q < W; q++) for (int r = 0; r < q; r++) { u64 m = 0; for (int x = r; x < W; x += q) m |= 1ull << x; M[q].push_back(m); }
    vector<u64> C{0}; for (auto& v : M) C.insert(C.end(), v.begin(), v.end()); vector<u64> P;
    for (u64 A : C) for (u64 B : C) { if (!(A & B)) P.push_back(A | B); if (!(B & ~A)) P.push_back(A & ~B); }
    sort(P.begin(), P.end()); P.erase(unique(P.begin(), P.end()), P.end()); long n = P.size();
    auto find = [&](u64 p) { auto it = lower_bound(P.begin(), P.end(), p); return it != P.end() && *it == p ? int(it-P.begin()) : -1; };
    vector<array<int, 2>> nx(n), pv(n);
    for (long i = 0; i < n; i++) for (u64 b = 0; b < 2; b++) nx[i][b] = find((P[i] >> 1) | (b << (W-1))), pv[i][b] = find(((P[i] << 1) & full) | b);
    auto reach = [&](vector<array<int, 2>>& g) { vector<char> s(n, 0); vector<int> st{0}; s[0] = 1; while (!st.empty()) { int i = st.back(); st.pop_back(); for (int k : g[i]) if (k >= 0 && !s[k]) s[k] = 1, st.push_back(k); } return s; };
    vector<char> inR = reach(nx), inQ = reach(pv); vector<u64> R; long nQ = 0; for (long i = 0; i < n; i++) { if (inR[i]) R.push_back(P[i]); nQ += inQ[i]; }
    struct Orb { int q1, q2, s2, del; }; vector<Orb> O;            // d = 1_{D1} + s2*1_{D2}; q = -1: no class;  q2 = -2: d = -1_{D1} + 1_{point}, zero on the first window
    O.push_back({-1, -1, 1, 0}); for (int q = 1; q < W; q++) O.push_back({q, -1, 1, 0}), O.push_back({q, -2, 1, 0});
    for (int q1 = 1; q1 < W; q1++) for (int q2 = 1; q2 < W; q2++) for (int s2 = -1; s2 <= 1; s2 += 2) if (s2 < 0 || q2 <= q1) for (int e = 0; e < __gcd(q1, q2); e++) O.push_back({q1, q2, s2, e});
    int zf = 0, zr = 0; long nf = 0, nr = 0, big = 0; u64 wf = 0, wr = 0; Orb of{}, orr{};
    #pragma omp parallel for schedule(dynamic, 1)
    for (long o = (long)O.size()-1; o >= 0; o--) {
      auto [q1, q2, s2, e] = O[o]; int u1 = max(q1, 1), u2 = max(q2, 1), l = u1/__gcd(u1, u2)*u2; vector<u64> one(l), bad(l); vector<vector<int>> start(l);
      for (int t = 0; t < l; t++) { u64 A = q1 < 0 ? 0 : M[q1][(l-t)%u1], B = q2 < 0 ? 0 : M[q2][(l-t+e)%u2];
        one[t] = s2 > 0 ? A ^ B : A & ~B; bad[t] = s2 > 0 ? A & B : B & ~A;
        if (q2 == -2) { one[t] = 0; bad[t] = A; if (__builtin_popcountll(A) == 1) start[t].push_back(find(0)); continue; }
        if (!bad[t]) start[t].push_back(find(one[t]));
        if (q2 < 0) for (int x = 0; x < W; x++) { int k = find(one[t] ^ (1ull << x)); if (k >= 0) start[t].push_back(k);       // one or (for d = points only) two points
            if (q1 < 0) for (int y = 0; y < x; y++) { k = find((1ull << x) | (1ull << y)); if (k >= 0) start[t].push_back(k); } } }
      bool fre = false, rig = false; for (auto& v : start) for (int k : v) (inQ[k] ? fre : rig) = true;
      int mf = 0, mr = 0; u64 xf = 0, xr = 0;
      if (fre) for (int t = 0; t < l; t++) { u64 on = one[t], bd = bad[t]; int m = 0; for (size_t i = 0; i < R.size(); i++) m = max(m, __builtin_popcountll((R[i] ^ on) | bd)); if (m > mf) mf = m, xf = on; }
      vector<bool> seen((size_t)l*n); vector<pair<int, int>> st; long cnt = 0;
      auto push = [&](int t, int k, bool q) { if (k < 0 || (q && inR[k]) || seen[(size_t)t*n+k]) return; seen[(size_t)t*n+k] = true; st.push_back({t, k}); };
      for (int pass = 0; pass < 2; pass++) { bool q = pass == 0; if (q ? !fre : !rig) continue;               // pass 0: starts in Q, outside R;  pass 1: starts not in Q
        for (int t = 0; t < l; t++) for (int k : start[t]) if (bool(inQ[k]) == q) push(t, k, q);
        while (!st.empty()) { auto [t, k] = st.back(); st.pop_back(); cnt++; int c = __builtin_popcountll((P[k] ^ one[t]) | bad[t]);
          if (q ? c > mf : c > mr) { if (q) mf = c, xf = P[k]; else mr = c, xr = P[k]; } for (int b = 0; b < 2; b++) push((t+1)%l, nx[k][b], q); }
        fill(seen.begin(), seen.end(), false); }
      #pragma omp critical
      { nf += fre; nr += rig; big += cnt; if (mf > zf) zf = mf, wf = xf, of = O[o]; if (mr > zr) zr = mr, wr = xr, orr = O[o]; }
    }
    auto str = [&](u64 w) { string s; for (int x = 0; x < W; x++) s += (w >> x & 1) ? '1' : '0'; return s; };
    printf("L=2 W=%2d: |P|=%7ld |R|=%7zu |Q|=%7ld  orbits: %5ld free, %5ld rigid;  zp free = %2d (q1=%d q2=%d s2=%+d)  zp rigid = %2d (q1=%d q2=%d s2=%+d, %s)\n",
      W, n, R.size(), nQ, nf, nr, zf, of.q1, of.q2, of.s2, zr, orr.q1, orr.q2, orr.s2, str(wr).c_str()); fflush(stdout);
  }
}
