// Numerical test of Lemma 4.5:  b/2-(M-m) <= -1 + cl + lambda, with adaptive refinement.
// Same random examples as num_top4.cpp (same generator, same order).  Every case that seems to violate the inequality
// on the basic grid, or in which the grid does not resolve the sign of the normal derivative at a boundary extremum,
// is computed again for the same u, region and xi on grids that are 3, 6 and 12 times finer.
// Usage: num_top5 trials seed
#include <bits/stdc++.h>
using namespace std;
typedef double db;
static mt19937_64 rng(12345);
static db U01(){ return uniform_real_distribution<db>(0,1)(rng);} static db N01(){ return normal_distribution<db>(0,1)(rng);}
struct Ex{ db RD,RG,off; int nw; vector<db> c,th,ph,kk,ha,hb; };
struct Grid{ int NT,NR; db hr; vector<db> lu,gx,gy; vector<signed char> sg; int b; bool tiny; };
struct Res{ int status; int M,m,cl,lam,leaves,pieces,b; db lhs,rhs; };   // status 0 ok, 1 ambiguous, 2 normal derivative not resolved
static void build(const Ex&e,int fac,Grid&g){
  g.NT=(int)(e.RD*90)*fac; g.NR=((int)((e.RG-e.RD)*28)+1)*fac+1; g.hr=(e.RG-e.RD)/(g.NR-1);
  int NT=g.NT,NR=g.NR; g.lu.assign((size_t)NT*NR,0); g.sg.assign((size_t)NT*NR,0); g.gx.assign(NT,0); g.gy.assign(NT,0);
  #pragma omp parallel for schedule(dynamic,8)
  for(int i=0;i<NR;i++){ db r=e.RD+i*g.hr; for(int j=0;j<NT;j++){ db t=2*M_PI*j/NT; db x=r*cos(t),y=r*sin(t); db u=e.off,ux=0,uy=0;
      for(int k=0;k<e.nw;k++){ db a=e.kk[k]*(cos(e.th[k])*x+sin(e.th[k])*y)+e.ph[k]; u+=e.c[k]*cos(a); if(i==0){ux-=e.c[k]*e.kk[k]*cos(e.th[k])*sin(a);uy-=e.c[k]*e.kk[k]*sin(e.th[k])*sin(a);} }
      size_t id=(size_t)i*NT+j; g.lu[id]=log(fabs(u)+1e-300); g.sg[id]=u>0?1:-1; if(i==0){g.gx[j]=ux/u;g.gy[j]=uy/u;}
      db s=0; for(int q=0;q<6;q++) s+=e.ha[q]*cos((q+1)*t)+e.hb[q]*sin((q+1)*t); db lim=e.RD+0.6+(e.RG-e.RD-0.6)*(0.5+0.5*tanh(s)); if(r>lim) g.sg[id]=0; }}
  g.b=0; vector<int> z; for(int j=0;j<NT;j++) if(g.sg[j]!=g.sg[(j+1)%NT]){ g.b++; z.push_back(j);} g.tiny=false;
  for(size_t q=0;q<z.size();q++){ int d=(z[(q+1)%z.size()]-z[q]+NT)%NT; if(z.size()>1&&d<10) g.tiny=true; }
}
static Res count(const Ex&e,const Grid&g,db xi,db yi){
  Res R; R.status=0; R.b=g.b; int NT=g.NT,NR=g.NR; size_t Nn=(size_t)NT*NR; const auto&sg=g.sg; vector<db> v(Nn);
  #pragma omp parallel for
  for(int i=0;i<NR;i++){ db r=e.RD+i*g.hr; for(int j=0;j<NT;j++){ db t=2*M_PI*j/NT; v[(size_t)i*NT+j]=g.lu[(size_t)i*NT+j]-xi*r*cos(t)-yi*r*sin(t);} }
  vector<char> typ(NT,0); int M=0,m=0; bool amb=false,unres=false;
  for(int j=0;j<NT;j++){ int jm=(j+NT-1)%NT,jp=(j+1)%NT; if(sg[jm]!=sg[j]||sg[jp]!=sg[j]) { if((sg[jm]!=sg[j]&&v[j]>v[jp])||(sg[jp]!=sg[j]&&v[j]>v[jm])) amb=true; continue;} db t=2*M_PI*j/NT; db dn=(g.gx[j]-xi)*cos(t)+(g.gy[j]-yi)*sin(t);
    bool mx=v[j]>v[jm]&&v[j]>v[jp], mn=v[j]<v[jm]&&v[j]<v[jp]; if(!mx&&!mn) continue;
    if(dn<0){ if(mx){M++;typ[j]=1;} else {m++;typ[j]=2;} }
    if(fabs(dn)<0.06) amb=true;
    db step=v[NT+j]-v[j]; if(sg[NT+j]==sg[j] && ((dn>0)!=(step>0))) unres=true; }
  if(amb){R.status=1;return R;} if(unres) R.status=2;
  vector<int> ord; ord.reserve(Nn); for(size_t k=0;k<Nn;k++) if(sg[k]) ord.push_back((int)k);
  sort(ord.begin(),ord.end(),[&](int a,int b){return v[a]>v[b];});
  vector<int> par(Nn,-1); vector<db> mxall(Nn), mxbd(Nn); vector<char> hasmin(Nn,0);
  auto F=[&](int x){ while(par[x]!=x){par[x]=par[par[x]];x=par[x];} return x;};
  int cl=0,lam=0,leaves=0;
  for(int k:ord){
    if(k<NT&&typ[k]==2){ int L=(k+NT-1)%NT,Q=(k+1)%NT; if(par[L]<0||par[Q]<0){R.status=1;return R;}
      int fl=F(L),fr=F(Q); if(fl==fr) cl++; else { for(int f:{fl,fr}) if(!hasmin[f]){ leaves++; if(mxbd[f]<mxall[f]) lam++; } hasmin[fl]=hasmin[fr]=1; } }
    par[k]=k; mxall[k]=v[k]; mxbd[k]=k<NT?v[k]:-1e300;
    int i=k/NT,j=k%NT,o[6],n=0; int jm=(j+NT-1)%NT,jp=(j+1)%NT; o[n++]=i*NT+jm;o[n++]=i*NT+jp; if(i+1<NR){o[n++]=(i+1)*NT+j;o[n++]=(i+1)*NT+jp;} if(i>0){o[n++]=(i-1)*NT+j;o[n++]=(i-1)*NT+jm;}
    for(int q=0;q<n;q++){ int w=o[q]; if(par[w]>=0&&sg[w]==sg[k]){ int a=F(w),c2=F(k); if(a!=c2){ par[a]=c2; mxall[c2]=max(mxall[c2],mxall[a]); mxbd[c2]=max(mxbd[c2],mxbd[a]); hasmin[c2]|=hasmin[a]; } } } }
  set<int> roots; for(int j=0;j<NT;j++) roots.insert(F(j));
  for(int f:roots) if(!hasmin[f]){ leaves++; if(mxbd[f]<mxall[f]) lam++; }
  R.M=M;R.m=m;R.cl=cl;R.lam=lam;R.leaves=leaves;R.pieces=roots.size(); R.lhs=g.b/2.0-(M-m); R.rhs=-1+cl+lam; return R;
}
int main(int argc,char**argv){
  int trials=atoi(argv[1]); rng.seed(atoi(argv[2]));
  long tot=0,eq=0,skipped=0,redo=0,first=0,left=0,viol=0,fewp=0;
  for(int tr=0;tr<trials;tr++){
    Ex e; e.RD=2+10*U01(); e.RG=e.RD+1+12*U01(); e.nw=2+(int)(20*U01()); int nw=e.nw; e.c.resize(nw);e.th.resize(nw);e.ph.resize(nw);e.kk.resize(nw);
    e.off=(U01()<0.7? 1.0:0.3)*sqrt((db)nw)*2.0*U01(); for(int i=0;i<nw;i++){e.c[i]=N01();e.th[i]=2*M_PI*U01();e.ph[i]=2*M_PI*U01();e.kk[i]=2.2*U01();}
    e.ha.resize(6);e.hb.resize(6); for(int i=0;i<6;i++){e.ha[i]=N01()/(i+1);e.hb[i]=N01()/(i+1);}
    Grid g; build(e,1,g); if(g.tiny){skipped+=12;continue;}
    vector<Grid> fine(3); vector<char> have(3,0); const int facs[3]={3,6,12};
    for(int xt=0;xt<12;xt++){
      db q=U01(); db rr=0.35*sqrt((1/(1-q)-1)/2)*U01(); db aa=2*M_PI*U01(); db xi=rr*cos(aa), yi=rr*sin(aa); if(rr>6){skipped++;continue;}
      Res R=count(e,g,xi,yi); if(R.status==1){skipped++;continue;}
      bool v0=R.lhs>R.rhs+1e-9; if(v0) first++;
      if(v0||R.status==2){ redo++; Res Q=R; int lv=0;
        for(;lv<3;lv++){ if(!have[lv]){build(e,facs[lv],fine[lv]);have[lv]=1;} Q=count(e,fine[lv],xi,yi); if(Q.status==0) break; }
        if(v0) printf("trial %d xi=(%.4f,%.4f) basic grid: b=%d M=%d m=%d cl=%d lam=%d lhs-rhs=%g status=%d | grid x%d: b=%d M=%d m=%d cl=%d lam=%d lhs-rhs=%g status=%d\n",tr,xi,yi,R.b,R.M,R.m,R.cl,R.lam,R.lhs-R.rhs,R.status,facs[min(lv,2)],Q.b,Q.M,Q.m,Q.cl,Q.lam,Q.lhs-Q.rhs,Q.status);
        if(Q.status!=0){left++;continue;} R=Q; }
      tot++; if(R.lhs>R.rhs+1e-9){viol++; printf("VIOLATION trial %d\n",tr);} if(fabs(R.lhs-R.rhs)<1e-9) eq++; if(R.pieces<R.b/2+1) fewp++;
    }
  }
  printf("tests %ld, violations %ld, equality %ld, fewer than b/2+1 pieces %ld | seeming violations on the basic grid %ld, recomputed %ld, still unresolved %ld, skipped as ambiguous %ld\n",tot,viol,eq,fewp,first,redo,left,skipped);
}
