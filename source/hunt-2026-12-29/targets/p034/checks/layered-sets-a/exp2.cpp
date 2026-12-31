// Experiment 2: trends in d.  (a) Hamming cubes B = {sum_j e_{(j,a_j)}} against A = basis; (b) unions of C ~ sqrt(d) translates; (c) matched sums with a = 6; (d) coefficient 2: the theorem fails, as it should
#include "count.hpp"
mt19937_64 rg(99);
K rnd128() { return ((K)rg() << 64) | rg(); }
vector<K> zb;
K unit(const Grp& G, int i) { switch (G.t) { case 2: assert(i < 128); return (K)1 << i; case 4: assert(i < 64); return (K)1 << (2 * i); case 3: assert(i < 42); return (K)1 << (3 * i); default: return zb[i]; } }
const char* gname(int t) { return t == 2 ? "F2^n" : t == 3 ? "F3^n" : t == 4 ? "Z4^n" : "Z"; }
int main() {
    zb.resize(400); for (auto& z : zb) z = rnd128();
    vector<K> buf;
    vector<Slot> P2 = {{0, 1}, {0, -1}, {1, 1}, {1, -1}};
    puts("(a) B = Hamming cube [t]^D in the span of A (B is not free; T(2,4) needs only A free): r/d^2 against ov/d");
    for (int ty : {2, 3, 4, 0}) for (auto [t, D] : vector<pair<int, int>>{{2, 2}, {2, 3}, {2, 4}, {2, 5}, {2, 6}, {3, 2}, {3, 3}, {4, 2}, {4, 3}, {8, 2}}) {
        Grp G{ty}; int d = 1; for (int i = 0; i < D; i++) d *= t;
        if ((ty == 3 && d > 40) || d > 64) continue;
        vector<Set> H(2); for (int i = 0; i < d; i++) H[0].push_back(unit(G, i));
        for (int i = 0; i < d; i++) { K v = 0; int x = i; for (int j = 0; j < D; j++) { v = G.add(v, unit(G, j * t + x % t)); x /= t; } H[1].push_back(v); }
        int ov = overlap(G, H[0], H[1]); long long r = rmax(G, H, P2, buf);
        printf("  %-5s t=%d D=%d d=%2d ov/d=%.4f  r/d^2=%.4f  r/(d*ov*log2(2d))=%.3f\n", gname(ty), t, D, d, ov / (double)d, r / (double)(d * d), r / (double)(d * ov * log2(2. * d)));
    }
    puts("(b) unions of C partial translates, d = C*l");
    for (int ty : {2, 0}) for (auto [C, l] : vector<pair<int, int>>{{2, 4}, {4, 4}, {8, 4}, {16, 4}, {4, 8}, {8, 8}, {4, 16}, {2, 32}}) {
        Grp G{ty}; int d = C * l; vector<Set> H(2);
        for (int i = 0; i < d; i++) { H[0].push_back(unit(G, i)); H[1].push_back(G.add(unit(G, d + i % C), unit(G, i))); }
        int ov = overlap(G, H[0], H[1]); long long r = rmax(G, H, P2, buf);
        printf("  %-5s C=%2d l=%2d d=%2d ov/d=%.4f  r/d^2=%.4f\n", gname(ty), C, l, d, ov / (double)d, r / (double)(d * d));
    }
    puts("(c) matched sums C = {a_i + b_i}: a = 3 (+A+B-C) and a = 6 (+A-A+B-B+C-C); all overlaps are 1");
    for (int ty : {2, 3, 4, 0}) for (int d : {6, 9, 12, 16}) {
        Grp G{ty}; if (ty == 3 && 2 * d > 42) continue;
        vector<Set> H(3); for (int i = 0; i < d; i++) { H[0].push_back(unit(G, i)); H[1].push_back(unit(G, d + i)); H[2].push_back(G.add(H[0][i], H[1][i])); }
        int ov = max({overlap(G, H[0], H[1]), overlap(G, H[0], H[2]), overlap(G, H[1], H[2])});
        long long r3 = rmax(G, H, {{0, 1}, {1, 1}, {2, -1}}, buf), r6 = rmax(G, H, {{0, 1}, {0, -1}, {1, 1}, {1, -1}, {2, -1}, {2, 1}}, buf);
        printf("  %-5s d=%2d ov=%d  a=3: r=%lld  r/d^1.5=%.3f   a=6: r=%lld r/d^3=%.4f\n", gname(ty), d, ov, r3, r3 / pow(d, 1.5), r6, r6 / pow(d, 3));
    }
    puts("(d) coefficient 2 is not allowed in Theorem 3.2: A free, B = 2A, equation 2h - g = u");
    for (int ty : {4, 0}) for (int d : {8, 32}) {
        Grp G{ty}; vector<Set> H(2); for (int i = 0; i < d; i++) { H[0].push_back(unit(G, i)); H[1].push_back(G.mul(2, H[0][i])); }
        printf("  %-5s d=%2d ov=%d r=%lld = d^{a/2}\n", gname(ty), d, overlap(G, H[0], H[1]), rmax(G, H, {{0, 2}, {1, -1}}, buf));
    }
}
