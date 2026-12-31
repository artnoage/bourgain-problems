// Adversarial search: maximise max_u r_Sigma(u) subject to overlap <= t.  A = basis (free of the given type), other sets are varied.
// For s = 2 the set B need not be free (my derivation of T(2,2k,eta) uses freeness of one set only) -> stronger test. For s = 3 freeness of all sets is imposed (rank test, finite types).
#include "count.hpp"
mt19937_64 rg;
static K unit(int t, int i) { return t == 2 ? (K)1 << i : t == 4 ? (K)1 << (2 * i) : (K)1 << (3 * i); }
static int rankp(int t, const Set& S, int n) {
    int p = t == 4 ? 2 : t, fb = t == 2 ? 1 : t == 4 ? 2 : 3, d = S.size();
    vector<vector<int>> M(d, vector<int>(n));
    for (int i = 0; i < d; i++) for (int j = 0; j < n; j++) M[i][j] = (int)((S[i] >> (fb * j)) & ((1 << fb) - 1)) % p;
    int r = 0; for (int c = 0; c < n && r < d; c++) { int q = -1; for (int i = r; i < d; i++) if (M[i][c]) { q = i; break; } if (q < 0) continue; swap(M[q], M[r]);
        for (int i = r + 1; i < d; i++) if (M[i][c]) { int f = (M[i][c] * (M[r][c] == 1 ? 1 : 2)) % p; for (int j = c; j < n; j++) M[i][j] = ((M[i][j] - f * M[r][j]) % p + p) % p; } r++; }
    return r;
}
int main(int argc, char** argv) {
    int t = atoi(argv[1]), d = atoi(argv[2]), cap = atoi(argv[3]); string P = argv[4]; bool freeB = atoi(argv[5]); int iters = atoi(argv[6]); rg.seed(atoi(argv[7]));
    vector<Slot> S; int s = 0;
    for (size_t i = 0; i < P.size(); i += 2) { S.push_back({P[i + 1] - 'A', P[i] == '+' ? 1 : -1}); s = max(s, P[i + 1] - 'A' + 1); }
    int n = min(d + 4, t == 2 ? 100 : t == 4 ? 60 : 40);
    Grp G{t}; vector<K> buf; vector<Set> H(s);
    for (int i = 0; i < d; i++) H[0].push_back(unit(t, i));
    auto rv = [&]() { K v = 0; int w = 1 + rg() % 4; for (int j = 0; j < w; j++) v = G.add(v, G.mul(rg() % t, unit(t, rg() % n))); return v; };
    auto valid = [&](const vector<Set>& H) {
        for (int x = 1; x < s; x++) { Set c = H[x]; sort(c.begin(), c.end()); if (unique(c.begin(), c.end()) != c.end()) return false; if ((freeB || s > 2) && rankp(t, H[x], n) < d) return false; }
        return true; };
    auto ovl = [&](const vector<Set>& H) { int o = 0; for (int x = 0; x < s; x++) for (int y = x + 1; y < s; y++) o = max(o, overlap(G, H[x], H[y])); return o; };
    long long bestAll = 0; int bestov = 0; vector<Set> bestH;
    int restarts = 6;
    for (int rs = 0; rs < restarts; rs++) {
        do { for (int x = 1; x < s; x++) { H[x].clear(); for (int i = 0; i < d; i++) H[x].push_back(rv()); } } while (!valid(H) || ovl(H) > cap);
        K u; double cur = rmax(G, H, S, buf, &u); double T0 = max(2.0, 0.02 * pow(d, S.size() / 2.0));
        for (int it = 0; it < iters; it++) {
            double T = T0 * pow(0.02, (double)it / iters);
            int x = 1 + rg() % (s - 1), i = rg() % d; K old = H[x][i];
            int mv = rg() % 10;
            if (mv < 7) {
                // solve for h in a random solution of the equation with right side u
                vector<int> pos; for (int b = 0; b < (int)S.size(); b++) if (S[b].x == x) pos.push_back(b);
                int b0 = pos[rg() % pos.size()]; K sum = u;
                for (int b = 0; b < (int)S.size(); b++) if (b != b0) sum = G.sub(sum, G.mul(S[b].c, H[S[b].x][rg() % d]));
                H[x][i] = G.mul(S[b0].c, sum);
            } else if (mv < 9) H[x][i] = G.add(old, G.mul(1 + rg() % (t - 1), unit(t, rg() % n)));
            else H[x][i] = rv();
            if (!valid(H) || ovl(H) > cap) { H[x][i] = old; continue; }
            K u2; double nw = rmax(G, H, S, buf, &u2);
            if (nw >= cur || exp((nw - cur) / T) > (rg() >> 11) * 0x1.0p-53) { cur = nw; u = u2; if (cur > bestAll) { bestAll = (long long)cur; bestov = ovl(H); bestH = H; } }
            else H[x][i] = old;
        }
    }
    double lg = log2((double)2 * d);
    printf("type %d d=%d cap=%d %s free=%d : best r=%lld ov=%d  r/d^(a/2)=%.3f  r/(d^(a/2-1)*ov)=%.3f  r/(d^(a/2-1)*ov*log2(2d))=%.3f\n", t, d, cap, P.c_str(), freeB, bestAll, bestov,
           bestAll / pow(d, S.size() / 2.0), bestAll / (pow(d, S.size() / 2.0 - 1) * bestov), bestAll / (pow(d, S.size() / 2.0 - 1) * bestov * lg));
    fflush(stdout);
}
