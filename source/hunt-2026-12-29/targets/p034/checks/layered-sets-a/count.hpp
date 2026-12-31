// Exact counting of r_Sigma(u) for all u, and exact overlaps. Group elements are 128-bit keys.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 K;
enum Gt { F2 = 2, F3 = 3, Z4 = 4, ZZ = 0 };
static inline K rep(unsigned long long lo, unsigned long long hi) { return ((K)hi << 64) | lo; }
static const K L2 = rep(0x5555555555555555ULL, 0x5555555555555555ULL);        // low bits of 2-bit fields (Z_4, 64 coordinates)
static K mk3() { K r = 0; for (int i = 0; i < 42; i++) r |= (K)1 << (3 * i); return r; }
static const K L3 = mk3();                                                     // low bits of 3-bit fields (F_3, 42 coordinates)
struct Grp {
    int t;
    inline K add(K a, K b) const {
        switch (t) {
            case 2: return a ^ b;
            case 4: return (a ^ b) ^ ((a & b & L2) << 1);
            case 3: { K s = a + b; K c = (s + L3) & (L3 << 2); return s - ((c >> 2) | (c >> 1)); }
            default: return a + b;
        }
    }
    inline K neg(K a) const {
        switch (t) {
            case 2: return a;
            case 4: return a ^ ((a & L2) << 1);
            case 3: { K lo = a & L3, hi = a & (L3 << 1); return (lo << 1) | (hi >> 1); }   // 1<->2
            default: return (K)0 - a;
        }
    }
    inline K sub(K a, K b) const { return add(a, neg(b)); }
    inline K mul(int c, K a) const { K r = 0; K x = c < 0 ? neg(a) : a; for (int i = 0; i < abs(c); i++) r = add(r, x); return r; }
};
typedef vector<K> Set;
// overlap: max over v, s of |(H+v) cap sH'|
static int overlap(const Grp& G, const Set& A, const Set& B) {
    int best = 0;
    for (int s = 1; s >= -1; s -= 2) {
        vector<K> v; v.reserve(A.size() * B.size());
        for (K b : B) for (K a : A) v.push_back(G.sub(s == 1 ? b : G.neg(b), a));
        sort(v.begin(), v.end());
        int run = 0; for (size_t i = 0; i < v.size(); i++) { run = (i && v[i] == v[i - 1]) ? run + 1 : 1; best = max(best, run); }
    }
    return best;
}
struct Slot { int x; int c; };
// all sums over families with h_b distinct for equal x
static void sums(const Grp& G, const vector<Set>& H, const vector<Slot>& S, vector<K>& out) {
    out.clear();
    int a = S.size(); vector<int> idx(a, -1); vector<K> part(a + 1, 0);
    vector<Set> cH(a);
    for (int b = 0; b < a; b++) for (K h : H[S[b].x]) cH[b].push_back(G.mul(S[b].c, h));
    int b = 0;
    while (b >= 0) {
        idx[b]++;
        if (idx[b] >= (int)cH[b].size()) { idx[b] = -1; b--; continue; }
        bool ok = true;
        for (int j = 0; j < b; j++) if (S[j].x == S[b].x && idx[j] == idx[b]) { ok = false; break; }
        if (!ok) continue;
        part[b + 1] = G.add(part[b], cH[b][idx[b]]);
        if (b == a - 1) out.push_back(part[a]); else b++;
    }
}
static long long rmax(const Grp& G, const vector<Set>& H, const vector<Slot>& S, vector<K>& buf, K* arg = nullptr) {
    sums(G, H, S, buf);
    sort(buf.begin(), buf.end());
    long long best = 0, run = 0;
    for (size_t i = 0; i < buf.size(); i++) { run = (i && buf[i] == buf[i - 1]) ? run + 1 : 1; if (run > best) { best = run; if (arg) *arg = buf[i]; } }
    return best;
}
// brute force m-freeness by meet in the middle; returns type (0 = infinity) or -1 if not m-free
static int mfree(const Grp& G, const Set& H, int m) {
    int d = H.size(), h = d / 2; vector<int> cand;
    for (int q = 2; q <= m; q++) { bool ok = true; for (K x : H) if (G.mul(q, x) != 0) ok = false; if (ok) cand.push_back(q); }
    cand.push_back(0);
    map<K, vector<vector<int>>> L;
    auto en = [&](int from, int to, int sgn, auto&& f) {
        int n = to - from; vector<int> c(n, -m);
        while (true) {
            K s = 0; for (int i = 0; i < n; i++) s = G.add(s, G.mul(sgn * c[i], H[from + i]));
            f(s, c);
            int i = 0; while (i < n && ++c[i] > m) c[i++] = -m; if (i == n) break;
        }
    };
    en(0, h, 1, [&](K s, const vector<int>& c) { L[s].push_back(c); });
    en(h, d, -1, [&](K s, const vector<int>& c2) {
        auto it = L.find(s); if (it == L.end()) return;
        for (auto& c1 : it->second) {
            vector<int> c = c1; c.insert(c.end(), c2.begin(), c2.end());
            vector<int> keep;
            for (int q : cand) { bool ok = true; for (int z : c) if (q == 0 ? z != 0 : z % q != 0) ok = false; if (ok) keep.push_back(q); }
            cand = keep;
        }
    });
    if (cand.empty()) return -1; return cand[0];
}
