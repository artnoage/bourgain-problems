// Random trees for Lemmas 3.3, 3.4 and 3.8 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md (written from scratch for this audit).
// All comparisons are exact (signed 128 bit integers); modes are at most about 2*10^9.
// usage: treesL seed number_of_trees mode
//   mode 0: vertices of F are only required to be good or bad (Lemma 3.4)
//   mode 1: all vertices of F are in the set P (hypothesis of Step 1), then Lemma 3.8 is tested as well
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <map>
#include <cmath>
using namespace std;
typedef long long ll; typedef __int128 LL;
static uint64_t S; static inline uint64_t rn(){ S+=0x9E3779B97F4A7C15ULL; uint64_t z=S; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
static inline ll ri(ll a,ll b){ return a+(ll)(rn()%(uint64_t)(b-a+1)); }
static inline double ru(){ return (rn()>>11)*(1.0/9007199254740992.0); }
struct Let{ ll n; int s; };                    // s=+1: u_n, s=-1: conj u_n
static inline ll br(ll n){ n=n<0?-n:n; return n<1?1:n; }
struct Info{ int r; bool k0; ll w1; ll w4; LL D; int np; ll i1,i2; ll v1,v2; };
static Info info(const vector<Let>&L){
  Info I; I.r=L.size(); map<ll,pair<int,int>> m; I.D=0;
  for(auto&x:L){ if(x.s>0) m[x.n].first++; else m[x.n].second++; I.D+= (LL)(-x.s)*x.n*x.n; }
  I.k0=true; I.w1=0; vector<ll> sp;
  for(auto&p:m){ int k=p.second.second-p.second.first; if(k){ I.k0=false; I.w1=max(I.w1,br(p.first)); } if(p.second.first==1&&p.second.second==1) sp.push_back(p.first); }
  vector<ll> a; for(auto&x:L) a.push_back(br(x.n)); sort(a.rbegin(),a.rend()); I.w4=a[3];
  sort(sp.begin(),sp.end(),[](ll x,ll y){ return br(x)>br(y); });
  I.np=sp.size(); I.i1=I.np>0?sp[0]:0; I.i2=I.np>1?sp[1]:0;
  I.v1=1; I.v2=1;
  for(auto&x:L){ bool in1=I.np>0&&x.n==I.i1, in2=I.np>1&&x.n==I.i2; if(!in1) I.v1=max(I.v1,br(x.n)); if(!in1&&!in2) I.v2=max(I.v2,br(x.n)); }
  return I;
}
static inline LL ab(LL x){ return x<0?-x:x; }
static bool good(const Info&I){ return !I.k0 && 8*ab(I.D)>=(LL)I.w1; }
static bool bad(const Info&I,const vector<Let>&L){ if(I.k0||I.r!=4) return false; for(auto&x:L) if(2*br(x.n)<I.w1) return false; return true; }
// membership in P with Gamma=2^10; returns q or 0
static ll inP(const vector<Let>&L){
  int r=L.size(); vector<int> id(r); for(int i=0;i<r;i++) id[i]=i; sort(id.begin(),id.end(),[&](int a,int b){ return br(L[a].n)>br(L[b].n); });
  ll v=br(L[id[2]].n); ll q=r*v; const Let&a=L[id[0]],&b=L[id[1]]; if((LL)br(b.n)<(LL)1024*q*q) return 0;
  if(a.n==b.n&&a.s!=b.s) return 0; return q; }
// V_l(x) <= F * V_l'(y), all as fractions max(1, i/v)
static bool leV(ll i,ll v,LL F,ll i2,ll v2){ // max(1,i/v) <= F*max(1,i2/v2)
  LL n1=i>v?i:1,d1=i>v?v:1,n2=i2>v2?i2:1,d2=i2>v2?v2:1; return n1*d2<=F*n2*d1; }
int main(int argc,char**argv){
  S=strtoull(argv[1],0,10)*1000003ULL+17; ll N=atoll(argv[2]); int mode=atoi(argv[3]);
  ll cnt=0,hyp=0,big1=0,big2=0,v33=0,va=0,vb=0,v38a=0,v38b=0,n38=0; ll only[4]={0,0,0,0},onlya[2]={0,0}; double mr33=0; ll y38=0;
  vector<vector<Let>> V; vector<vector<int>> eq;
  for(ll it=0;it<N;it++){
    int nv= mode? (int)ri(2,4):(int)ri(2,7); vector<int> r(nv),pl(nv),mi(nv),par(nv,-1),ps(nv,0);
    for(int v=0;v<nv;v++){ int t=ri(0,9); r[v]= t<6?4:(t<9?6:8); if(mode&&v>0&&r[v]==4&&ri(0,1)) r[v]=6; pl[v]=mi[v]=r[v]/2; }
    bool ok=true;
    for(int v=1;v<nv&&ok;v++){ int tr=0; for(;;){ int p=ri(0,v-1); int s=ri(0,1)?1:-1; if((s>0?pl[p]:mi[p])>0){ par[v]=p; ps[v]=s; (s>0?pl[p]:mi[p])--; (s>0?mi[v]:pl[v])--; break; } if(++tr>50){ok=false;break;} } }
    if(!ok) continue;
    int root=ri(0,nv-1);
    // leaves
    vector<int> lv; vector<int> ls; for(int v=0;v<nv;v++){ for(int a=0;a<pl[v];a++){lv.push_back(v);ls.push_back(1);} for(int a=0;a<mi[v];a++){lv.push_back(v);ls.push_back(-1);} }
    int Lf=lv.size(); if(Lf<4) continue; vector<ll> n(Lf,0); vector<char> used(Lf,0);
    double top=ru()*9.2; ll i=(ll)pow(10.0,top)+ri(0,3); if(ri(0,1)) i=-i; int npair=ri(0,9)<8?2:1; if(Lf<6&&ri(0,1)) npair=1;
    ll j; { int t=ri(0,5); double sc=pow(10.0,ru()*3); ll d=(ll)sc*(ri(0,1)?1:-1)*ri(0,3); if(t==0) j=i+d; else if(t==1) j=-i+d; else if(t==2) j=(ll)(i*ru())+d; else if(t==3) j=i/2+d; else j=(ll)pow(10.0,ru()*top)*(ri(0,1)?1:-1)+d; if(j==i) j=i+1; }
    auto pick=[&](int s)->int{ for(int t=0;t<200;t++){ int a=ri(0,Lf-1); if(!used[a]&&ls[a]==s) return a; } return -1; };
    int a1=pick(1); if(a1<0) continue; used[a1]=1; n[a1]=i; int a2=pick(-1); if(a2<0) continue; used[a2]=1; n[a2]=i;
    if(npair==2){ int b1=pick(1); if(b1<0) continue; used[b1]=1; n[b1]=j; int b2=pick(-1); if(b2<0) continue; used[b2]=1; n[b2]=j; }
    double low=ru()*min(top,ri(0,3)?2.0:9.0); int last=-1; ll sum=0;
    for(int a=0;a<Lf;a++) if(!used[a]){ ll x=(ll)(pow(10.0,ru()*low)*(ru()*2)); if(ri(0,1)) x=-x; if(ri(0,7)==0) x=0; n[a]=x; sum+=ls[a]*x; last=a; }
    if(last<0) { if(sum!=0) continue; } else { sum-=ls[last]*n[last]; n[last]=-ls[last]*sum; }
    // letters of the vertices; the letter on the edge v->par[v] at v is (E[v], -ps[v]), at par[v] (E[v], ps[v])
    vector<ll> mom(nv,0); for(int a=0;a<Lf;a++) mom[lv[a]]+=ls[a]*n[a];
    vector<ll> E(nv,0); for(int v=nv-1;v>=1;v--){ // sum over subtree of v of s*n equals ps*E  (the letter at par carries charge ps)
      E[v]=ps[v]*mom[v]; mom[par[v]]+=mom[v]; }
    V.assign(nv,vector<Let>()); for(int a=0;a<Lf;a++) V[lv[a]].push_back({n[a],ls[a]});
    for(int v=1;v<nv;v++){ V[v].push_back({E[v],-ps[v]}); V[par[v]].push_back({E[v],ps[v]}); }
    bool big=false; for(int v=0;v<nv;v++){ ll c=0,m=0; for(auto&x:V[v]){c+=x.s;m+=x.s*x.n; if(br(x.n)>4000000000LL) big=true;} if(c||m){ printf("BUG momentum\n"); return 1; } }
    if(big) continue;
    cnt++;
    vector<Let> la; for(int a=0;a<Lf;a++) la.push_back({n[a],ls[a]});
    Info I=info(la); ll R=Lf+2*(nv-1); vector<Info> J; for(int v=0;v<nv;v++) J.push_back(info(V[v]));
    // Lemma 3.3: W(la)<=R^2 max W(la_v).  W^2=max(1,w1/(64 r^2 w4^2))
    if(!I.k0){ long double W=max((long double)1,sqrtl((long double)I.w1)/(8.0L*I.r*I.w4)),mx=1; for(auto&K:J) if(!K.k0) mx=max(mx,sqrtl((long double)K.w1)/(8.0L*K.r*K.w4)); double q=W/(mx*R*R); if(q>mr33) mr33=q; if(q>1) v33++; }
    // hypotheses of Lemma 3.4
    bool h=true; ll cls=0; int cl=-1; for(int v=0;v<nv&&h;v++) if(v!=root){ if(mode==0){ if(!good(J[v])&&!bad(J[v],V[v])) h=false; } else { ll q=inP(V[v]); if(!q) h=false; else { int e=0; while((2LL<<e)<=q) e++; if(cl==-1) cl=e; else if(cl!=e) cl=-2; if(!good(J[v])){ printf("BUG P not good\n"); return 1;} } } }
    if(!h) continue; hyp++;
    if(I.np==0) continue;
    ll i1=br(I.i1),i2=br(I.i2); if((LL)i1>(LL)2*R*R*I.v1) big1++; if((LL)i1>(LL)8*R*R*R*R*I.v2) big2++;
    { bool A=false,B=false; for(int v=0;v<nv;v++){ if(leV(i1,I.v1,(LL)2*R*R,J[v].np?br(J[v].i1):1,J[v].v1)) A=true; if(v!=root&&good(J[v])&&J[v].w1>=i1) B=true; } if(!A&&!B){ va++; } if(A&&!B) onlya[0]++; if(B&&!A) onlya[1]++; }
    { bool A=false,B=false,C1=false,C2=false; for(int v=0;v<nv;v++){ if(leV(i1,I.v2,(LL)8*R*R*R*R,J[v].np?br(J[v].i1):1,J[v].v2)) A=true; if(v!=root&&good(J[v])&&2*(LL)J[v].w1>=i1) B=true;
        if(I.np>1){ if(leV(i1,2*i2,1,J[v].np?br(J[v].i1):1,J[v].v1)) C1=true; /* i<=2 j V1 */ { LL nn=J[v].np&&br(J[v].i1)>J[v].v1?br(J[v].i1):1,dd=J[v].np&&br(J[v].i1)>J[v].v1?J[v].v1:1; C1= C1 || ((LL)i1*dd<=(LL)2*i2*nn);} if(v!=root&&good(J[v])&&2*(LL)J[v].w1>=i2) C2=true; } }
      bool C=C1&&C2; if(!A&&!B&&!C){ vb++; if(vb<4){ printf("VIOLATION b: R=%lld\n",R); for(int v=0;v<nv;v++){ for(auto&x:V[v]) printf("(%lld,%c) ",x.n,x.s>0?'+':'-'); printf(v==root?" root\n":"\n"); } } } if(A&&!B&&!C) only[0]++; if(!A&&B&&!C) only[1]++; if(!A&&!B&&C) only[2]++; }
    if(mode==1&&cl>=0){ n38++; ll p=1LL<<cl; if((LL)I.v1*R*R<p) v38a++; bool ok2=(LL)I.v2*2*R*R>=p; if(!ok2&&I.np>1){ ll d=llabs(llabs(I.i1)-llabs(I.i2)); ll ys[3]={i1,i2,d}; for(ll y:ys) if(y<=p&&(LL)p<=(LL)2*R*y) ok2=true; if(ok2) y38++; } if(!ok2) v38b++; }
  }
  printf("seed %s mode %d trees %lld hyp %lld V1>2R^2: %lld V2>8R^4: %lld | L3.3 viol %lld maxratio %.4f | L3.4a viol %lld (only 1st %lld, only 2nd %lld) | L3.4b viol %lld (only 1st %lld, 2nd %lld, 3rd %lld) | L3.8 cases %lld viol a %lld b %lld (second alt. needed %lld)\n",argv[1],mode,cnt,hyp,big1,big2,v33,mr33,va,onlya[0],onlya[1],vb,only[0],only[1],only[2],n38,v38a,v38b,y38);
}
