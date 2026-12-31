// Experiment 1: unit tests of the counter; random m-free sets; structured families (unions of partial translates); special families
#include "count.hpp"
mt19937_64 rg(12345);
K rnd128() { return ((K)rg() << 64) | rg(); }
// basis elements of the group
K unit(const Grp& G, int i, const vector<K>& zb) {
    switch (G.t) { case 2: return (K)1 << i; case 4: return (K)1 << (2 * i); case 3: return (K)1 << (3 * i); default: return zb[i]; }
}
string pat(const vector<Slot>& S) { string s; for (auto& z : S) { s += (z.c > 0 ? "+" : "-"); s += char('A' + z.x); } return s; }
const char* gname(int t) { return t == 2 ? "F2^n" : t == 3 ? "F3^n" : t == 4 ? "Z4^n" : "Z"; }

int main() {
    vector<K> buf;
    // --- unit tests of group arithmetic
    for (int t : {2, 3, 4}) {
        Grp G{t}; int fb = t == 2 ? 1 : t == 4 ? 2 : 3;
        for (int rep = 0; rep < 2000; rep++) {
            int n = 40; vector<int> a(n), b(n); K x = 0, y = 0;
            for (int i = 0; i < n; i++) { a[i] = rg() % t; b[i] = rg() % t; x |= (K)a[i] << (fb * i); y |= (K)b[i] << (fb * i); }
            K s = G.add(x, y), d = G.sub(x, y);
            for (int i = 0; i < n; i++) {
                int mask = (1 << fb) - 1;
                assert((int)((s >> (fb * i)) & mask) == (a[i] + b[i]) % t);
                assert((int)((d >> (fb * i)) & mask) == ((a[i] - b[i]) % t + t) % t);
            }
        }
    }
    puts("arithmetic ok");
    vector<K> zb(128); for (auto& z : zb) z = rnd128();
    // --- Lemma 3.1 (ii) and random sets
    puts("RANDOM independent sets: d, overlap, max_u r(u) and ratio r/d^{a/2}");
    vector<vector<Slot>> pats = {
        {{0, 1}, {1, 1}}, {{0, 1}, {0, -1}, {1, 1}}, {{0, 1}, {0, 1}, {1, 1}, {1, 1}}, {{0, 1}, {0, -1}, {1, 1}, {1, -1}},
        {{0, 1}, {1, 1}, {2, 1}}, {{0, 1}, {0, -1}, {1, 1}, {2, 1}}, {{0, 1}, {0, -1}, {1, 1}, {1, -1}, {2, 1}}, {{0, 1}, {0, -1}, {1, 1}, {1, -1}, {2, 1}, {2, -1}},
        {{0, 1}, {0, 1}, {0, 1}, {1, 1}, {1, 1}, {1, 1}}, {{0, 1}, {0, -1}, {0, 1}, {1, -1}, {1, 1}, {1, -1}}};
    for (int t : {2, 3, 4, 0}) {
        Grp G{t};
        for (int d : {6, 10, 14}) {
            int n = t == 0 ? 0 : d + 2;
            vector<Set> H(3);
            for (auto& S : H) {
                // random invertible-ish: take random vectors until independent (checked with m = type, i.e. rank)
                while (true) {
                    S.clear();
                    for (int i = 0; i < d; i++) {
                        if (t == 0) S.push_back((K)(rg() >> 4));      // random integers < 2^60
                        else { K v = 0; for (int j = 0; j < n; j++) v = G.add(v, G.mul(rg() % t, unit(G, j, zb))); S.push_back(v); }
                    }
                    if (t == 0) { if (d > 6 || mfree(G, S, 10) == 0) break; else continue; }
                    // independence over Z_t: rank mod p of the reductions
                    int p = t == 4 ? 2 : t; int fb = t == 2 ? 1 : t == 4 ? 2 : 3;
                    vector<vector<int>> M(d, vector<int>(n));
                    for (int i = 0; i < d; i++) for (int j = 0; j < n; j++) M[i][j] = (int)((S[i] >> (fb * j)) & ((1 << fb) - 1)) % p;
                    int r = 0; for (int c = 0; c < n && r < d; c++) { int q = -1; for (int i = r; i < d; i++) if (M[i][c]) { q = i; break; } if (q < 0) continue; swap(M[q], M[r]);
                        for (int i = 0; i < d; i++) if (i != r && M[i][c]) { int f = M[i][c] * (M[r][c] == 1 ? 1 : 2) % p; for (int j = 0; j < n; j++) M[i][j] = ((M[i][j] - f * M[r][j]) % p + p) % p; } r++; }
                    if (r == d) break;
                }
            }
            int ov = max({overlap(G, H[0], H[1]), overlap(G, H[0], H[2]), overlap(G, H[1], H[2])});
            printf("%s d=%d n=%d ov=%d :", gname(t), d, n, ov);
            for (auto& P : pats) {
                double tot = pow(d, P.size()); if (tot > 3e7) continue;
                long long r = rmax(G, H, P, buf);
                printf("  %s %lld (%.3f)", pat(P).c_str(), r, r / pow(d, P.size() / 2.0));
            }
            // one set only: Lemma 3.1 (ii)
            for (int a = 1; a <= 4; a++) for (int sg = 0; sg < (1 << a); sg++) {
                vector<Slot> P; for (int b = 0; b < a; b++) P.push_back({0, (sg >> b & 1) ? 1 : -1});
                long long r = rmax(G, H, P, buf); long long f = 1; for (int b = 2; b <= a; b++) f *= b; assert(r <= f);
            }
            puts("");
        }
    }
    // --- unions of C partial translates of one free set, with u-aligned translates, s = 2 and 3
    puts("\nUNIONS OF C PARTIAL TRANSLATES: A = {g_a}, B = union_c (z_c + s_c g_a, a in I_c), D = union_c (w_c + s'_c g_a, a in J_c)");
    for (int t : {2, 3, 4, 0}) {
        Grp G{t};
        for (int d : {12, 24}) for (int C : {1, 2, 3, 4, 6, 12}) {
            if (t == 3 && d == 24) continue;   // 42 coordinates only
            vector<Set> H(3);
            for (int i = 0; i < d; i++) H[0].push_back(unit(G, i, zb));
            vector<int> pj(d); iota(pj.begin(), pj.end(), 0); shuffle(pj.begin(), pj.end(), rg);
            for (int i = 0; i < d; i++) { int c = i % C; H[1].push_back(G.add(unit(G, d + c, zb), unit(G, i, zb))); int c2 = pj[i] % C; H[2].push_back(G.add(unit(G, d + C + c2, zb), unit(G, i, zb))); }
            int o1 = overlap(G, H[0], H[1]), o2 = overlap(G, H[0], H[2]), o3 = overlap(G, H[1], H[2]);
            printf("%s d=%d C=%d ov=(%d,%d,%d)/d=%.3f :", gname(t), d, C, o1, o2, o3, max({o1, o2, o3}) / (double)d);
            for (auto& P : pats) {
                double tot = pow(d, P.size()); if (tot > 3e7) continue;
                long long r = rmax(G, H, P, buf);
                printf("  %s %.3f", pat(P).c_str(), r / pow(d, P.size() / 2.0));
            }
            puts("");
        }
    }
    // --- special families: H2 = H1 + v, H2 = -H1 + v (overlap d), H3 = matched sums, H2 = 2 H1
    puts("\nSPECIAL FAMILIES");
    for (int t : {2, 3, 4, 0}) {
        Grp G{t}; int d = 12;
        auto run = [&](const char* nm, vector<Set> H) {
            printf("%s d=%d %-34s ov=(%d", gname(t), (int)H[0].size(), nm, overlap(G, H[0], H[1])); if (H.size() > 2) printf(",%d,%d", overlap(G, H[0], H[2]), overlap(G, H[1], H[2])); printf(") :");
            for (auto& P : pats) { int mx = 0; for (auto& z : P) mx = max(mx, z.x); if (mx >= (int)H.size()) continue; if (pow(d, P.size()) > 3e7) continue;
                long long r = rmax(G, H, P, buf); printf("  %s %.3f", pat(P).c_str(), r / pow(d, P.size() / 2.0)); }
            puts("");
        };
        Set A, B, S; for (int i = 0; i < d; i++) { A.push_back(unit(G, i, zb)); B.push_back(unit(G, d + i, zb)); S.push_back(G.add(A[i], B[i])); }
        Set T, N, D2, W; for (int i = 0; i < d; i++) { T.push_back(G.add(A[i], unit(G, 2 * d, zb))); N.push_back(G.sub(unit(G, 2 * d, zb), A[i])); D2.push_back(G.mul(2, A[i])); W.push_back(G.add(A[i], A[(i + 1) % d])); }
        run("B=A+v", {A, T}); run("B=v-A", {A, N}); run("C=matched sums a_i+b_i", {A, B, S}); if (t != 2) run("B=2A", {A, D2}); run("B={a_i+a_{i+1}} (cyclic)", {A, W});
    }
}
