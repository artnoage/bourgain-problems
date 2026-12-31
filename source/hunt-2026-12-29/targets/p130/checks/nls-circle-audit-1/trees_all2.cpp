// Exhaustive test of Lemmas 3.3, 3.4(a), 3.4(b) for all trees with n+1 vertices of degree 4
// (one of them, the root, may also have degree 6), n = 1..4, in the regime of separated scales:
// leaves = (i,+),(i,-),(j,+),(j,-) and small letters. Exact integers. The constants 2R^2, 8R^4 of the text
// are replaced by the much smaller number KK (default 64), so that the case distinction itself is tested.
// usage: trees_all n rootdeg small thread nthreads KK
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <string>
using namespace std;
typedef long long ll; typedef __int128 LL;
struct L{ll n;int s;};
static inline ll br(ll n){n=n<0?-n:n;return n<1?1:n;}
static int KK=64;
struct Info{bool k0;ll w1;ll w4;double V1,V2,W;bool good,bad;bool kiNZ;ll i1,i2;bool h1,h2;LL D;};
static Info info(const L*l,int r,ll I){
  Info f; f.k0=true;f.w1=0;f.D=0;f.kiNZ=false;f.h1=f.h2=false;f.i1=f.i2=0;
  ll md[16];int kp[16],km[16];int c=0;
  for(int a=0;a<r;a++){int b=0;for(;b<c;b++)if(md[b]==l[a].n)break; if(b==c){md[c]=l[a].n;kp[c]=km[c]=0;c++;} if(l[a].s>0)kp[b]++;else km[b]++;}
  for(int b=0;b<c;b++){int k=km[b]-kp[b]; if(k){f.k0=false;f.w1=max(f.w1,br(md[b]));f.D+=(LL)k*md[b]*md[b]; if(md[b]==I)f.kiNZ=true;}}
  ll m[16];for(int a=0;a<r;a++)m[a]=br(l[a].n); sort(m,m+r,[](ll x,ll y){return x>y;}); f.w4=r>=4?m[3]:1;
  // simple pairs sorted
  int sp[16],ns=0; for(int b=0;b<c;b++) if(kp[b]==1&&km[b]==1) sp[ns++]=b;
  sort(sp,sp+ns,[&](int x,int y){return br(md[x])>br(md[y]);});
  f.V1=f.V2=1;
  if(ns>0){f.h1=true;f.i1=md[sp[0]]; ll v1=1,v2=1; int p2=ns>1?sp[1]:-1; if(p2>=0){f.h2=true;f.i2=md[p2];}
    for(int b=0;b<c;b++){ if(b==sp[0])continue; v1=max(v1,br(md[b])); if(b!=p2) v2=max(v2,br(md[b])); }
    f.V1=max(1.0,(double)br(f.i1)/v1); f.V2=max(1.0,(double)br(f.i1)/v2);
  }
  f.W=1; if(!f.k0) f.W=max(1.0,sqrt((double)f.w1)/(8.0*r*f.w4));
  LL aD=f.D<0?-f.D:f.D; f.good=!f.k0 && 8*aD>=(LL)f.w1; f.bad=!f.k0 && r==4; if(f.bad) for(int a=0;a<r;a++) if(2*br(l[a].n)<f.w1) f.bad=false;
  return f;
}
int main(int argc,char**argv){
  int n=atoi(argv[1]); int rootdeg=atoi(argv[2]); int S=atoi(argv[3]); int th=atoi(argv[4]),nt=atoi(argv[5]); if(argc>6)KK=atoi(argv[6]);
  int nv=n+1; int nl=4*n+rootdeg-2*n; int s=nl-4; // small leaves
  // all labelled trees
  vector<vector<array<int,2>>> trees;
  if(nv==2) trees.push_back({{{0,1}}});
  else { int L0=nv-2; ll tot=1; for(int a=0;a<L0;a++)tot*=nv; for(ll c=0;c<tot;c++){ vector<int>p(L0); ll x=c; for(int a=0;a<L0;a++){p[a]=x%nv;x/=nv;} vector<int>d(nv,1); for(int a:p)d[a]++; vector<array<int,2>>e; vector<char>used(nv,0); for(int a:p){ for(int v=0;v<nv;v++) if(d[v]==1&&!used[v]){ e.push_back({v,a}); used[v]=1; d[a]--; break;} } int u=-1; for(int v=0;v<nv;v++) if(!used[v]){ if(u<0)u=v; else e.push_back({u,v}); } trees.push_back(e);} }
  // small configurations: s/2 plus letters and s/2 minus letters with equal sums, values in -S..S (S<0: {0,..,-S})
  vector<ll> vals; if(S>=0) for(int a=-S;a<=S;a++) vals.push_back(a); else for(int a=0;a<=-S;a++) vals.push_back(a);
  vector<vector<ll>> ms; { vector<int> id(s/2,0); while(true){ vector<ll> v; for(int a:id) v.push_back(vals[a]); ms.push_back(v); int p=s/2-1; while(p>=0&&id[p]==(int)vals.size()-1)p--; if(p<0)break; int x=id[p]+1; for(int a=p;a<s/2;a++)id[a]=x; } }
  vector<vector<L>> small; for(auto&a:ms)for(auto&b:ms){ ll q=0; for(ll x:a)q+=x; for(ll x:b)q-=x; if(q==0){ vector<L> v; for(ll x:a)v.push_back({x,1}); for(ll x:b)v.push_back({x,-1}); small.push_back(v);} }
  const ll X=1000000000000LL; vector<ll> js={1000000LL,-1000000LL,X-1,X+1-2,-X,-X+1,X/2,X-1000000LL,-X+1000000LL};
  js.erase(js.begin()+3);
  ll cnt=0,hyp=0,fail33=0,fail34a=0,fail34b=0,alt1=0,alt2=0,alt3only=0,alt2only=0,alt1only=0,sitE=0,badki=0; double w33=0;
  ll work=0, diffv=0;
  for(size_t ti=0;ti<trees.size();ti++){
    auto&e=trees[ti]; vector<int>deg(nv,0); for(auto&x:e){deg[x[0]]++;deg[x[1]]++;}
    vector<int>cap(nv); bool ok=true; for(int v=0;v<nv;v++){cap[v]=(v==0?rootdeg:4)-deg[v]; if(cap[v]<0)ok=false;} if(!ok)continue;
    // orientation: for each edge the set of vertices on the side of x[1]
    vector<unsigned> side(e.size()); for(size_t a=0;a<e.size();a++){ unsigned m=1u<<e[a][1]; bool ch=true; while(ch){ch=false; for(size_t b=0;b<e.size();b++) if(b!=a){ int p=e[b][0],q=e[b][1]; bool P=m>>p&1,Q=m>>q&1; if(P!=Q){m|=(1u<<p)|(1u<<q);ch=true;} }} side[a]=m; }
    vector<int> as(nl,0),c=cap; 
    // recursion over assignments
    int pos=0; vector<int> cur(nl,-1);
    while(pos>=0){
      int v=cur[pos]; if(v>=0)c[v]++; v++; while(v<nv&&c[v]==0)v++;
      if(v>=nv){cur[pos]=-1;pos--;continue;}
      cur[pos]=v;c[v]--; if(pos<nl-1){pos++;cur[pos]=-1;continue;}
      // complete assignment
      work++; if(work%nt==th){
      for(ll J:js) for(auto&sm:small){
        L lf[16]; lf[0]={X,1};lf[1]={X,-1};lf[2]={J,1};lf[3]={J,-1}; for(int a=0;a<s;a++)lf[4+a]=sm[a];
        cnt++;
        L vt[6][8]; int nn[6]={0,0,0,0,0,0}; for(int a=0;a<nl;a++){int w=cur[a]; vt[w][nn[w]++]=lf[a];}
        bool good=true;
        for(size_t a=0;a<e.size()&&good;a++){ int q=0; ll p=0; for(int b=0;b<nl;b++) if(side[a]>>cur[b]&1){q+=lf[b].s;p+=lf[b].s*lf[b].n;} if(q!=1&&q!=-1){good=false;break;} L cc={q*p,q}; vt[e[a][0]][nn[e[a][0]]++]=cc; vt[e[a][1]][nn[e[a][1]]++]={cc.n,-q}; }
        if(!good)continue;
        Info f=info(lf,nl,X); if(!f.h1||br(f.i1)!=X)continue; ll I=f.i1;
        Info g[6]; for(int v2=0;v2<nv&&good;v2++){ g[v2]=info(vt[v2],nn[v2],I); if(v2>0&&!(g[v2].good||g[v2].bad))good=false; }
        if(!good)continue; hyp++;
        // Lemma 3.3
        double mw=1,m1=1,m2=1; bool g1=false,g1h=false,gj=false; bool kiOther=false;
        for(int v2=0;v2<nv;v2++){ mw=max(mw,g[v2].W);m1=max(m1,g[v2].V1);m2=max(m2,g[v2].V2); if(v2>0&&g[v2].good){ if(g[v2].w1>=br(I))g1=true; if(2*g[v2].w1>=br(I))g1h=true; if(f.h2&&2*g[v2].w1>=br(f.i2))gj=true;} if(v2>0&&g[v2].kiNZ){kiOther=true; if(!g[v2].good)badki++;} }
        if(!kiOther)sitE++;
        w33=max(w33,f.W/mw); if(f.W>KK*mw)fail33++;
        if(!(f.V1<=KK*m1||g1)) fail34a++;
        bool a1=f.V2<=KK*m2,a2=g1h,a3=f.h2&&gj&&br(I)<=2*br(f.i2)*m1;
        if(a1)alt1++; if(a2)alt2++; if(a3&&!a1&&!a2){alt3only++; if(cur[0]!=cur[1])diffv++; } if(a2&&!a1&&!a3)alt2only++; if(a1&&!a2&&!a3)alt1only++;
        if(!(a1||a2||a3)){ fail34b++; if(fail34b<=3){ printf("FAIL b: "); for(int v2=0;v2<nv;v2++){printf("[");for(int a=0;a<nn[v2];a++)printf("(%lld,%c)",vt[v2][a].n,vt[v2][a].s>0?'+':'-');printf("] ");} printf("\n"); } }
      }}
    }
  }
  printf("n=%d rootdeg=%d S=%d KK=%d th=%d: trees %lld, hypotheses true %lld, fail 3.3 %lld (worst W ratio %.3g), fail 3.4a %lld, fail 3.4b %lld; only alt1 %lld, only alt2 %lld, only alt3 %lld; situation E %lld; bad non-root vertices with k_i!=0: %lld; only alt3 with the leaves (i,+-) at different vertices: %lld\n",n,rootdeg,S,KK,th,cnt,hyp,fail33,w33,fail34a,fail34b,alt1only,alt2only,alt3only,sitE,badki,diffv);
}
