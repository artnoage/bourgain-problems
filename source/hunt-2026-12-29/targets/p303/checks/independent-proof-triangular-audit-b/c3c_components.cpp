// Component count, third version: c3b_components.cpp with a test for the tangential contact at e1=1. It gives 7 components. Auditor B.
// All walls are graphs over r in the variable c = cos(beta) in (-1,1):
//   S > 0      <=>  c > m(r)
//   (N4)       <=>  region II and c = vM(r)
//   (N5)       <=>  region II, V<=1 and ( c = cos(beta_1) or c = cos(beta_3) )      [beta = +-beta_j mod 2pi  <=> cos equal]
// Nodes = (r grid point, open c-interval between consecutive walls).  Two intervals over neighbouring grid points are joined iff on
// all KS subdivision points of the segment there is an interval with a compatible sign vector ( sign(c-vM), sign(c-cos b1), sign(c-cos b3) ),
// "compatible" = equal, where a sign is undefined (V>1) it is a wild card.  No use of b_1,b_2,b_3 or of the table of types.
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <map>
#include <array>
#include <string>
using namespace std;
typedef double D;
struct Iv { int n; D a[6], b[6]; signed char s[6][3]; signed char e; };
static D ell2(D r0, D r1, D r2) {
    D A = r0*r0, B = r1*r1, C = r2*r2, lo = 0, hi = A;
    for (int i = 0; i < 70; i++) { D u = 0.5*(lo+hi);
        D k = sqrt(max(A-u,0.0))*(1/sqrt(B-u)+1/sqrt(C-u)) - 1; if (k > 0) lo = u; else hi = u; }
    return 0.5*(lo+hi);
}
static bool inB(D r0, D r1, D r2) { return r0 > 0 && r0 < r1 && r1 < r2 && r1+r2 < 1+r0; }
static Iv intervals(D r0, D r1, D r2) {
    Iv I; I.n = 0;
    D A = r0*r0, B = r1*r1, C = r2*r2, e1 = A+B+C, e2 = A*B+B*C+C*A, g = r0*r1*r2;
    D m = (4*e2-(1-e1)*(1-e1))/(8*g);
    I.e = e1 < 1 ? -1 : 1;
    if (m >= 1) return I;
    D w[3]; bool d[3] = {false,false,false};
    if (1/r0 < 1/r1+1/r2) {
        w[0] = e2/(2*g); d[0] = true;
        D l2 = ell2(r0,r1,r2), l = sqrt(l2), t1 = sqrt(B-l2), t2 = sqrt(C-l2), t0 = -t1*t2/(t1+t2), V = t0+t1+t2, q = -t0*t1*t2;
        if (V <= 1) { D K = sqrt(1-V*V); d[1] = d[2] = true;
            w[1] = (K*l*l2 + V*(l2*V+q))/g; w[2] = (-K*l*l2 + V*(l2*V+q))/g; }
    }
    vector<D> v; v.push_back(max(m,-1.0)); v.push_back(1.0);
    for (int i = 0; i < 3; i++) if (d[i] && w[i] > v[0] && w[i] < 1) v.push_back(w[i]);
    sort(v.begin(), v.end());
    for (size_t i = 0; i+1 < v.size(); i++) if (v[i+1]-v[i] > 1e-13) {
        D c = 0.5*(v[i]+v[i+1]); I.a[I.n] = v[i]; I.b[I.n] = v[i+1];
        for (int k = 0; k < 3; k++) I.s[I.n][k] = d[k] ? (c > w[k] ? 1 : -1) : 0;
        I.n++; }
    return I;
}
struct UF { vector<int> p; int find(int x) { while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; } return x; }
    void uni(int a, int b) { a = find(a); b = find(b); if (a != b) p[max(a,b)] = min(a,b); } };
static bool comp(const signed char* a, const signed char* b) { for (int k = 0; k < 3; k++) if (a[k] && b[k] && a[k] != b[k]) return false; return true; }
static string label(D a, D b, D c, D co) {     // table of the text, only for the comparison
    D be = acos(co), A=a*a,B=b*b,C=c*c,e1=A+B+C,e2=A*B+B*C+C*A,g=a*b*c;
    if (1/a > 1/b+1/c) return "I";
    D PI = M_PI, vM=e2/(2*g), mm=vM-(1-e1)*(1-e1)/(8*g), bmax=mm<=-1?PI:acos(mm);
    D l2=ell2(a,b,c),l=sqrt(l2),t1=sqrt(B-l2),t2=sqrt(C-l2),t0=-t1*t2/(t1+t2),V=t0+t1+t2,q=-t0*t1*t2,gam=atan2(l2*V+q,l*l2);
    D b1=V*V+l2<=1?gam-asin(V):bmax, b2=acos(min(vM,1.0)), b3=V*V+9*l2<=1?PI-gam-asin(V):bmax;
    if (be<min(b1,b2)) return "A"; if (be>b3) return "E"; if (be>max(b1,b2)) return e1<1?"C-":"C+"; return b1<b2?"B":"D";
}
int main(int argc, char** argv) {
    int N = argc > 1 ? atoi(argv[1]) : 100, KS = argc > 2 ? atoi(argv[2]) : 4;
    // optional zoom box around r*: r = r* + z*(x-r*) for grid x (z=1: whole domain)
    D z = argc > 3 ? atof(argv[3]) : 1.0;
    D rs[3] = {1/3.,2/3.,2/3.};
    auto X = [&](int i, int c) { D x = (i+0.5+0.11*c)/N; return rs[c]+z*(x-rs[c]); };
    vector<array<int,3>> P; vector<int> start; vector<Iv> IV;
    vector<int> idx((size_t)(N+1)*(N+1)*(N+1), -1);
    auto key = [&](int i, int j, int k) { return ((size_t)i*(N+1)+j)*(N+1)+k; };
    int nn = 0;
    for (int i = 0; i <= N; i++) for (int j = 0; j <= N; j++) for (int k = 0; k <= N; k++) {
        D a = X(i,0), b = X(j,1), c = X(k,2);
        if (!inB(a,b,c)) continue;
        if (fabs(1/a-1/b-1/c) < 1e-11) continue;
        Iv I = intervals(a,b,c); if (I.n == 0) continue;
        idx[key(i,j,k)] = P.size(); P.push_back({i,j,k}); start.push_back(nn); IV.push_back(I); nn += I.n;
    }
    UF uf; uf.p.resize(nn); for (int i = 0; i < nn; i++) uf.p[i] = i;
    int nb[13][3]; int m = 0;
    for (int a = -1; a <= 1; a++) for (int b = -1; b <= 1; b++) for (int c = -1; c <= 1; c++)
        if (a > 0 || (a == 0 && b > 0) || (a == 0 && b == 0 && c > 0)) { nb[m][0]=a; nb[m][1]=b; nb[m][2]=c; m++; }
    long edges = 0;
    for (size_t u = 0; u < P.size(); u++) { auto p = P[u];
        for (int t = 0; t < 13; t++) {
            int i = p[0]+nb[t][0], j = p[1]+nb[t][1], k = p[2]+nb[t][2];
            if (i < 0 || j < 0 || k < 0 || i > N || j > N || k > N) continue;
            int v = idx[key(i,j,k)]; if (v < 0) continue;
            D a0 = X(p[0],0), b0 = X(p[1],1), c0 = X(p[2],2), a1 = X(i,0), b1 = X(j,1), c1 = X(k,2);
            bool s0 = 1/a0 < 1/b0+1/c0, bad = false;
            vector<Iv> chain; 
            for (int s = 1; s <= KS; s++) { D f = (D)s/KS, a = a0+f*(a1-a0), b = b0+f*(b1-b0), c = c0+f*(c1-c0);
                if (!inB(a,b,c) || (1/a < 1/b+1/c) != s0) { bad = true; break; }
                chain.push_back(s == KS ? IV[v] : intervals(a,b,c)); }
            if (bad) continue;
            for (int x = 0; x < IV[u].n; x++) {
                vector<int> cur(1, x); const Iv* I = &IV[u];
                for (auto& J : chain) { vector<int> nx;
                    for (int zz = 0; zz < J.n; zz++) for (int y : cur) if (comp(I->s[y], J.s[zz]) && !(J.s[zz][0] < 0 && I->s[y][0] < 0 && J.e != I->e)) { nx.push_back(zz); break; }
                    cur = nx; I = &J; if (cur.empty()) break; }
                for (int zz : cur) { uf.uni(start[u]+x, start[v]+zz); edges++; }
            }
        } }
    map<int,long> sz; for (int i = 0; i < nn; i++) sz[uf.find(i)]++;
    vector<pair<long,int>> L; for (auto& x : sz) L.push_back({x.second, x.first});
    sort(L.rbegin(), L.rend());
    printf("N=%d KS=%d zoom=%g r-nodes %zu interval-nodes %d edges %ld components %zu\n", N, KS, z, P.size(), nn, edges, L.size());
    map<int,array<D,5>> info; map<int,map<string,long>> lab;
    for (size_t u = 0; u < P.size(); u++) { D a = X(P[u][0],0), b = X(P[u][1],1), c = X(P[u][2],2);
        for (int x = 0; x < IV[u].n; x++) { int f = uf.find(start[u]+x); D co = 0.5*(IV[u].a[x]+IV[u].b[x]), be = acos(co);
            D dist = sqrt((a-rs[0])*(a-rs[0])+(b-rs[1])*(b-rs[1])+(c-rs[2])*(c-rs[2])+be*be);
            if (!info.count(f) || dist < info[f][0]) info[f] = {dist,a,b,c,be};
            lab[f][label(a,b,c,co)]++; } }
    int shown = 0; long small = 0, smalln = 0; map<string,int> nc; long mixed = 0;
    for (auto& x : L) { string s; for (auto& y : lab[x.second]) s += y.first+":"+to_string(y.second)+" ";
        if (lab[x.second].size() == 1) nc[lab[x.second].begin()->first]++; else mixed++;
        if (shown < 16) { auto& f = info[x.second]; printf("  size %9ld labels %-26s nearest node to (r*,0): dist %.4f r=(%.4f,%.4f,%.4f) beta=%.4f\n", x.first, s.c_str(), f[0], f[1], f[2], f[3], f[4]); shown++; }
        else { small++; smalln += x.first; } }
    printf("  further components: %ld with together %ld nodes; mixed labels: %ld\n  components per label:", small, smalln, mixed);
    for (auto& x : nc) printf(" %s:%d", x.first.c_str(), x.second); printf("\n");
}
