// Direct test of Lemma 3.2 for h=2 (quadruple precision).
// S: 6 atoms of prob 1/18, two atoms of prob 1/3.  A_1: sets of prob <=1/6 (42), A_2: prob <=1/18 (7).
// Phi(omega) = sum_i K_i sum_{A in A_i} phi_A^i(omega) + |S(omega-omega')|, in the normalised coordinates of the proof.
// The minimiser over Z is found by the method of centres of gravity; then we test omega in Z_A^{(3)} for all A in A_2.
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <random>
#include <cmath>
#include <string>
typedef __float128 R;
struct P2{R x,y;};
static P2 operator+(P2 a,P2 b){return {a.x+b.x,a.y+b.y};}
static P2 operator-(P2 a,P2 b){return {a.x-b.x,a.y-b.y};}
static P2 operator*(R t,P2 a){return {t*a.x,t*a.y};}
static R dot(P2 a,P2 b){return a.x*b.x+a.y*b.y;}
static R crs(P2 a,P2 b){return a.x*b.y-a.y*b.x;}
static R nrm(P2 a){return sqrtq(dot(a,a));}
const R EPS=1.0Q/72;
const int n=8;
R pr[n]; P2 z[n]; R s1,s2;
typedef std::vector<P2> Poly;
Poly poly(const R*lo,const R*hi){
  // vertices of {sum p a z : sum p a=1, lo<=a<=hi}, counterclockwise
  std::vector<double> th; std::vector<R> thq;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){P2 d=z[i]-z[j]; if(nrm(d)==0)continue; thq.push_back(atan2q(d.x,-d.y));}
  std::sort(thq.begin(),thq.end());
  Poly V;
  int m=thq.size();
  for(int k=0;k<m;k++){
    R a=thq[k],b=(k+1<m)?thq[k+1]:thq[0]+2*M_PIq;
    if(b-a<1e-30Q)continue;
    R c=(a+b)/2; P2 u={cosq(c),sinq(c)};
    int id[n]; for(int i=0;i<n;i++)id[i]=i;
    std::sort(id,id+n,[&](int i,int j){return dot(z[i],u)>dot(z[j],u);});
    R rest=1; P2 v={0,0};
    for(int i=0;i<n;i++){rest-=pr[i]*lo[i]; v=v+(pr[i]*lo[i])*z[i];}
    for(int q=0;q<n;q++){int i=id[q]; R cc=pr[i]*(hi[i]-lo[i]); if(cc>rest)cc=rest; v=v+cc*z[i]; rest-=cc;}
    if(V.empty()||nrm(v-V.back())>1e-28Q)V.push_back(v);
  }
  while(V.size()>1&&nrm(V.back()-V[0])<=1e-28Q)V.pop_back();
  return V;
}
// signed distance to the boundary (positive inside)
R depth(const Poly&V,P2 w){int m=V.size(); R best=1e30Q; if(m<3)return -1; for(int i=0;i<m;i++){P2 e=V[(i+1)%m]-V[i]; R d=crs(e,w-V[i])/nrm(e); if(d<best)best=d;} return best;}
R phi(P2 u){R t=EPS*dot(u,u); R r=sqrtq(1-t); R T=s1+s2; R D=EPS*(s1*s1*u.x*u.x+s2*s2*u.y*u.y)+2*s1*s2*t/(1+r); R Q=T*T-D; return D/(T+sqrtq(Q));}
P2 gphi(P2 u){R t=EPS*dot(u,u); R r=sqrtq(1-t); R T=s1+s2; R D=EPS*(s1*s1*u.x*u.x+s2*s2*u.y*u.y)+2*s1*s2*t/(1+r); R Q=T*T-D; R Rr=sqrtq(Q); return {EPS*u.x*(s1*s1+s1*s2/r)/Rr,EPS*u.y*(s2*s2+s1*s2/r)/Rr};}
// min_{y in V} phi(w-y): returns the residual u
P2 resid(const Poly&V,P2 w){
  int m=V.size(); if(depth(V,w)>=0)return {0,0};
  R best=1e30Q; P2 bu={0,0};
  for(int i=0;i<m;i++){
    P2 a=V[i],e=V[(i+1)%m]-V[i];
    if(crs(e,w-a)>=0)continue; // not visible
    // minimise f(t)=phi(w-a-t e) on [0,1]; f'(t)=-<g,e>
    R lo=0,hi=1; 
    R f0=-dot(gphi(w-a),e), f1=-dot(gphi(w-a-e),e); R t;
    if(f0>=0)t=0; else if(f1<=0)t=1; else {
      R fl=f0,fh=f1; t=0.5Q; int side=0;
      for(int k=0;k<200;k++){
        t=(lo*fh-hi*fl)/(fh-fl); if(!(t>lo&&t<hi))t=(lo+hi)/2; if(k%5==4)t=(lo+hi)/2;
        R f=-dot(gphi(w-a-t*e),e); if(f==0)break; if(f<0){lo=t;fl=f;if(side==-1)fh/=2;side=-1;}else{hi=t;fh=f;if(side==1)fl/=2;side=1;}
        if(hi-lo<1e-33Q)break;}
    }
    P2 u=w-a-t*e; R v=phi(u); if(v<best){best=v;bu=u;}
  }
  return bu;
}
Poly cut(const Poly&V,P2 c,P2 g){ // keep {w: <g,w-c> <= 0}
  Poly W; int m=V.size();
  for(int i=0;i<m;i++){P2 a=V[i],b=V[(i+1)%m]; R fa=dot(g,a-c),fb=dot(g,b-c); if(fa<=0)W.push_back(a); if((fa<0&&fb>0)||(fa>0&&fb<0)){R t=fa/(fa-fb); W.push_back(a+t*(b-a));}}
  return W;
}
bool centroid(const Poly&V,P2&c,R&area){int m=V.size(); if(m<3)return false; area=0; P2 s={0,0}; P2 o=V[0]; for(int i=1;i+1<m;i++){R a=crs(V[i]-o,V[i+1]-o)/2; area+=a; s=s+(a/3)*((V[i]-o)+(V[i+1]-o));} if(!(area>0))return false; c=o+(1/area)*s; return true;}
int main(int argc,char**argv){
  int seed=atoi(argv[1]),trials=atoi(argv[2]); int modeK=atoi(argv[3]); // 0: constants of the text; 1: K1=K2=K_1(text); 2: K1=K2=100
  std::mt19937_64 g(seed); std::normal_distribution<double> N(0,1); std::uniform_real_distribution<double> U(0,1);
  for(int i=0;i<6;i++)pr[i]=1.0Q/18; pr[6]=pr[7]=1.0Q/3;
  R worst=1e30Q; int viol=0,cnt=0; double worstratio=0;
  for(int tr=0;tr<trials;tr++){
    double taus[4]={1,0.5,0.1,0.02}; R tau=taus[g()%4]; if(tau==0.1)tau=0.1Q; if(tau==0.02)tau=0.02Q;
    P2 x[n]; double an=pow(10,-8*U(g)*U(g)); double ang=6.28*U(g); int kind=g()%4;
    for(int i=0;i<n;i++){double a=N(g),b=N(g); if(kind==1){a*=exp(2*N(g));b*=exp(2*N(g));} if(kind==2){a=(i<6)?10*N(g):0.1*N(g); b=(i<6)?10*N(g):0.1*N(g);} if(kind==3){a=(int)(g()%3)-1;b=(int)(g()%3)-1;} b*=an; x[i]={(R)(a*cos(ang)-b*sin(ang)),(R)(a*sin(ang)+b*cos(ang))};}
    P2 m={0,0}; for(int i=0;i<n;i++)m=m+pr[i]*x[i];
    R c11=0,c12=0,c22=0; for(int i=0;i<n;i++){P2 d=x[i]-m; c11+=pr[i]*d.x*d.x; c12+=pr[i]*d.x*d.y; c22+=pr[i]*d.y*d.y;}
    R trc=c11+c22,det=c11*c22-c12*c12; if(!(det>1e-26Q*trc*trc))continue; R disc=sqrtq((c11-c22)*(c11-c22)/4+c12*c12); R l1=trc/2+disc,l2=det/l1; s1=sqrtq(l1);s2=sqrtq(l2);
    R tt=atan2q(2*c12,c11-c22)/2; P2 e1={cosq(tt),sinq(tt)},e2={-sinq(tt),cosq(tt)};
    for(int i=0;i<n;i++){P2 d=x[i]-m; z[i]={dot(d,e1)/s1,dot(d,e2)/s2};}
    // orthonormality check
    R o11=0,o12=0,o22=0; for(int i=0;i<n;i++){o11+=pr[i]*z[i].x*z[i].x;o12+=pr[i]*z[i].x*z[i].y;o22+=pr[i]*z[i].y*z[i].y;} if(fabsq(o11-1)+fabsq(o12)+fabsq(o22-1)>1e-9Q)continue;
    R scale=1/s1; s1*=scale; s2*=scale; // homogeneity
    std::vector<int> F1,F2; for(int M=0;M<64;M++){int c=__builtin_popcount(M); if(c<=3)F1.push_back(M); if(c<=1)F2.push_back(M);}
    auto mk=[&](int M,int lev){R t=tau*lev/3; R lo[n],hi[n]; for(int i=0;i<n;i++){lo[i]=-t;hi[i]=((M>>i)&1)?t:2+t;} return poly(lo,hi);};
    std::vector<Poly> Z1,Z2,Z3; for(int M:F1)Z1.push_back(mk(M,1)); for(int M:F2){Z2.push_back(mk(M,2));Z3.push_back(mk(M,3));}
    R lo[n],hi[n]; for(int i=0;i<n;i++){lo[i]=-3;hi[i]=3;} Poly Z=poly(lo,hi);
    R zmax=sqrtq(2*18.0Q); R vs=tau/(3*zmax); R K1=12/(EPS*vs*vs); R K2=K1*(1+K1*42); if(modeK==1)K2=K1; if(modeK==2){K1=K2=100;}
    // omega' random point of Z
    P2 wp={0,0}; {R tot=0; for(auto&v:Z){R w=-logq((R)U(g)+1e-12Q); wp=wp+w*v; tot+=w;} wp=(1/tot)*wp;}
    Poly L=Z; P2 c; R area; P2 best=wp; 
    auto grad=[&](P2 w,bool withnorm)->P2{P2 G={0,0}; for(auto&V:Z1){P2 u=resid(V,w); if(u.x!=0||u.y!=0)G=G+K1*gphi(u);} for(auto&V:Z2){P2 u=resid(V,w); if(u.x!=0||u.y!=0)G=G+K2*gphi(u);} if(withnorm){P2 d=w-wp; P2 Sd={s1*d.x,s2*d.y}; R nn=nrm(Sd); if(nn>0)G=G+(1/nn)*P2{s1*Sd.x,s2*Sd.y};} return G;};
    // is omega' itself the minimiser?  |S^{-1} grad| <= 1
    P2 g0=grad(wp,false); bool atp=(sqrtq(g0.x*g0.x/(s1*s1)+g0.y*g0.y/(s2*s2))<=1);
    if(!atp){
      for(int it=0;it<600;it++){ if(!centroid(L,c,area))break; best=c; R diam=0; for(auto&v:L)diam=std::max(diam,nrm(v-c)); if(diam<1e-24Q)break; P2 G=grad(c,true); if(G.x==0&&G.y==0)break; L=cut(L,c,G); if(L.size()<3)break; }
    }
    R d=1e30Q; for(auto&V:Z3){R q=depth(V,best); if(q<d)d=q;}
    cnt++; if(d<worst)worst=d; if(d<0){viol++;}
    if(d/vs<worstratio)worstratio=(double)(d/vs);
  }
  printf("mode %d seed %d: trials %d, min depth of omega in the Z_A^(3) = %.6g, violations %d, min depth/varsigma %.4g\n",modeK,seed,cnt,(double)worst,viol,worstratio);
}
