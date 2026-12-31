// Own numerical test of the law (G.13) of Appendix G at a fixed t (evidence only, not a proof).
// s_smooth = 1 (one given label), two labels.
// Label 1 is conditioned: i_1 = 1; the slope of its function alternates between +1 and -1 on the shells
//   q0^{-(k+1)} < 4|y| <= q0^{-k}, k = 0,...,K-1.   (Its vector component has the small weight pi_1(1) = 0.001.)
// Label 2 has M equally likely values; the slope of the i-th function is 1 (mode 0; mode 1: the sign of label 1) on the
//   shells in E_i and 0 elsewhere.  mode 0: only shells on which label 1 has the slope +1; every such shell lies in exactly r of the
//   M sets.  mode 1: every shell lies in exactly r of the M sets.  mode B>1: blocks of 2B-1 shells.  So (G.1) holds with eta_2 = r/M.
// The program solves the fast diffusion, alpha and g forward in s, the registers Q_J, bar Q_J forward in s, and
//   d_sigma V = [ c u' - (c/lambda)(lambda F0)' ]',  V = u + F0(u),  F0 = (eta(u) Psi(p)-p) alpha + (kappa/2) u (Q_J+bar Q_J)
// backward in s (implicit Euler, Newton) for every value of i_2, on [-1/2,1/2] with reflection (that is period 2, even data about 1/2).
// The grid is geometric in |y| and is coarsened near 0 when l(s) grows, so that many scales can be treated.
// It prints sup E|u| and E|u| near (0,n_0), divided by etabar^2.
// usage: lawsim K lamtype kappa K1 A clock M r mode Ncells dn seed eta1 q0
//   clock: 1 = registers Q_J of (G.12);  2 = only the register Q of [V];  0 = no damping (kappa = 0)
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef vector<double> V;
struct Grid{ int N; V f,Y,W,D; vector<int> beg; }; // faces, centres, widths, distances of centres (D[j]: j to j+1), beg: first cell of the previous (finer) grid
static void finish(Grid&g){ g.N=g.f.size()-1; g.Y.resize(g.N);g.W.resize(g.N);g.D.assign(g.N,1.0); for(int j=0;j<g.N;j++){g.Y[j]=0.5*(g.f[j]+g.f[j+1]);g.W[j]=g.f[j+1]-g.f[j];} for(int j=0;j+1<g.N;j++) g.D[j]=g.Y[j+1]-g.Y[j]; }

// e_j x_j + F_{j+1/2} - F_{j-1/2} = r_j,  F_{j+1/2} = ap_j x_j - am_j x_{j+1},  no flux at the ends.  Elimination without subtractions.
static void solve(int N,const V&e,const V&ap,const V&am,V&r){
  static thread_local V Pp,S; Pp.resize(N+1);S.resize(N+1); Pp[0]=S[0]=0;
  for(int j=0;j+1<N;j++){ double q=e[j]+S[j], d=1/(q+ap[j]); Pp[j+1]=(ap[j]*d)*(r[j]+Pp[j]); S[j+1]=(am[j]*d)*q; }
  r[N-1]=(r[N-1]+Pp[N-1])/(e[N-1]+S[N-1]);
  for(int j=N-2;j>=0;j--) r[j]=(r[j]+Pp[j]+am[j]*r[j+1])/(e[j]+S[j]+ap[j]);
}
// one implicit step of  d_s v = ((c/lam)(lam v)')' - (Nn/ds)(v-src)
static void step(const Grid&g,const V&lam,const V&cl,double ds,V&v,double Nn,const double*src){
  static thread_local V e,ap,am; int N=g.N; e.resize(N);ap.resize(N);am.resize(N);
  for(int j=0;j<N;j++){ e[j]=g.W[j]*(1+Nn); v[j]=g.W[j]*(v[j]+(src?Nn*src[j]:0)); if(j+1<N){ double k=ds*cl[j]/g.D[j]; ap[j]=k*lam[j]; am[j]=k*lam[j+1]; } }
  solve(N,e,ap,am,v);
}
static void steplam(const Grid&g,V&lam,double ds){ int N=g.N; V mu(N),e(N),k(N),r(N); for(int j=0;j<N;j++) mu[j]=sqrt(lam[j]);
  for(int j=0;j+1<N;j++) k[j]=ds/g.D[j];
  // Newton for mu^2 - ds mu'' = lam_old, written for the new value
  for(int it=0;it<60;it++){ double er=0; for(int j=0;j<N;j++){ e[j]=2*mu[j]*g.W[j]; r[j]=g.W[j]*(lam[j]+mu[j]*mu[j]); } solve(N,e,k,k,r);
    for(int j=0;j<N;j++){ er=max(er,fabs(r[j]-mu[j])/mu[j]); mu[j]=r[j]; } if(er<1e-13) break; }
  for(int j=0;j<N;j++) lam[j]=mu[j]*mu[j]; }
static void coef(const V&lam,V&cc,V&cl){ int N=lam.size(); cc.assign(N,0);cl.assign(N,0); for(int j=0;j+1<N;j++){ double cf=0.5*(1/sqrt(lam[j])+1/sqrt(lam[j+1])); cc[j]=cf; cl[j]=cf*cf*cf; } }
static void restrict_(const Grid&fine,const Grid&co,V&v){ V z(co.N); for(int i=0;i<co.N;i++){ double s=0; int b=co.beg[i],e=(i+1<co.N?co.beg[i+1]:fine.N); for(int j=b;j<e;j++) s+=fine.W[j]*v[j]; z[i]=s/co.W[i]; } v.swap(z); }
static void prolong(const Grid&fine,const Grid&co,V&v,V&u){ V z(fine.N),zu(fine.N); for(int i=0;i<co.N;i++){ int b=co.beg[i],e=(i+1<co.N?co.beg[i+1]:fine.N); double sl=0,su=0;
    if(i>0&&i+1<co.N){ sl=(v[i+1]-v[i-1])/(co.Y[i+1]-co.Y[i-1]); su=(u[i+1]-u[i-1])/(co.Y[i+1]-co.Y[i-1]); }
    for(int j=b;j<e;j++){ z[j]=v[i]+sl*(fine.Y[j]-co.Y[i]); zu[j]=u[i]+su*(fine.Y[j]-co.Y[i]); } } v.swap(z); u.swap(zu); }

static const double PI=M_PI;
static double rho0(double z){ z=fabs(z); if(z<=1) return z*z; if(z<=2){double x=z-1; return 1+2*x+x*x/2+(1-cos(PI*x))/(PI*PI);} return 3.5+2/(PI*PI)+3*(z-2); }
static double rho1(double z){ z=fabs(z); if(z<=0.5) return 0; if(z<=1){double x=z-0.5; return x*x/2-(1-cos(2*PI*x))/(4*PI*PI);} double x=z-1; return 0.125-2/(4*PI*PI)+0.5*x+x*x; }
static double Fd(double w){ double t=w-1; if(t<=0) return 0; if(t>=1) return 1; return t*t*t*(10-15*t+6*t*t); }
static const int GQ=12; static double gx[GQ],gw[GQ];
static void gauss(){ for(int i=0;i<GQ;i++){ double x=cos(PI*(i+0.75)/(GQ+0.5)),dp=1; for(int it=0;it<100;it++){ double p0=1,p1=x; for(int k=2;k<=GQ;k++){double p2=((2*k-1)*x*p1-(k-1)*p0)/k;p0=p1;p1=p2;} dp=GQ*(x*p1-p0)/(x*x-1); double dx=p1/dp; x-=dx; if(fabs(dx)<1e-15) break; } gx[i]=0.5*(1+x); gw[i]=1/((1-x*x)*dp*dp); } }
static double t1,t2,t0;
static double Ups(double r1,double r2){ double R=max(t0,max(r1,r2)),s=0; double rr[3]={t0,r1,r2}; for(int i=0;i<GQ;i++){ double p=1; for(double x:rr) if(x>0) p*=Fd((1+gx[i])*R/x); s+=gw[i]*(1-p);} return R*(1+s); }
static double Phi(double z1,double z2){ return t1*t1*rho0(z1/t1)+t2*t2*rho0(z2/t2)+Ups(t1*t1*rho1(z1/t1),t2*t2*rho1(z2/t2)); }

int main(int argc,char**argv){
  auto arg=[&](int i,double d){return argc>i?atof(argv[i]):d;};
  int K=arg(1,8),lt=arg(2,0); double kap=arg(3,0.25),K1=arg(4,8),A=arg(5,1.25); int clock=arg(6,1),M=arg(7,16),r=arg(8,1),mode=arg(9,0),N0=arg(10,1200); double dn=arg(11,0.04); int seed=arg(12,1); double eta1=arg(13,0.0625),q0=arg(14,8),lq=log(q0);
  if(q0<=1.2){ fprintf(stderr,"q0 must be larger than 1.2\n"); return 1; }
  double pi1=0.001,eta2=double(r)/M,eb=sqrt(eta1)+sqrt(eta2),A1=K1*A,be1=1/(eb*sqrt(eta1)),be2=1/(eb*sqrt(eta2)),bb=1.0/6;
  t1=sqrt(eta1)/(16*eb); t2=sqrt(eta2)/(16*eb); double rr1=0.125-2/(4*PI*PI); t0=min(eb*eb,0.5*rr1*min(t1*t1,t2*t2)); gauss(); if(clock==0) kap=0;
  double ymin=0.25*pow(q0,-K),ga=ymin/3,gb=asinh(0.5/ga); vector<Grid> gr(1); { Grid&g=gr[0]; g.f.resize(N0+1); for(int j=0;j<=N0;j++) g.f[j]=ga*sinh(gb*(2.0*j/N0-1)); finish(g); }
  auto shell=[&](double y){ y=fabs(y); if(y>0.25) return -1; int k=floor(-log(4*y)/lq); return min(max(k,0),K); }; // 0..K-1, innermost K
  const Grid g0=gr[0];
  auto cellmean=[&](function<double(double)> f){ V v(g0.N); for(int j=0;j<g0.N;j++){ double s=0; for(int i=0;i<16;i++) s+=f(g0.f[j]+(i+0.5)/16*g0.W[j]); v[j]=s/16; } return v; };
  auto zero=[&](V&v){ double s=0,l=0; for(int j=0;j<g0.N;j++){ s+=g0.W[j]*v[j]; if(fabs(g0.Y[j])>0.25) l+=g0.W[j]; } for(int j=0;j<g0.N;j++) if(fabs(g0.Y[j])>0.25) v[j]-=s/l; };
  V f1=cellmean([&](double y){ int k=shell(y); return k<0?0.0:(k%2==0?1.0:-1.0); }); zero(f1);
  mt19937_64 rng(seed); vector<vector<char>> E(M,vector<char>(K+1,0)); int per=mode==0?2:mode==1?1:2*mode, len=mode<=1?1:2*mode-1;
  for(int k=0;k<=K;k+=per){ vector<int> p(M); iota(p.begin(),p.end(),0); shuffle(p.begin(),p.end(),rng); for(int i=0;i<r;i++) for(int q=k;q<k+len&&q<=K;q++) E[p[i]][q]=1; }
  vector<V> f2(M); for(int i=0;i<M;i++){ f2[i]=cellmean([&](double y){int k=shell(y); return k<0?0.0:double(E[i][k])*(mode==1&&k%2?-1:1);}); zero(f2[i]); }
  double sup2=0; for(int j=0;j<g0.N;j++){ double s=0; for(int i=0;i<M;i++) s+=fabs(f2[i][j])/M; sup2=max(sup2,s);}
  V lam=cellmean([&](double y)->double{ int k=shell(y); double z=max(fabs(y),ymin); if(k<0) k=0;
    switch(lt){case 0:return 1; case 1:return k%2?30.:1.; case 2:return k%2?1.:30.; case 3:return pow(z,-0.9); case 4:return pow(z,1.5); case 5:return (k/2)%2?100.:1.; case 6:return pow(z,-0.5)*(k%2?20:1); case 7:return pow(z,1.0)*(k%2?20:1);} return 1; });
  double lam00=0; for(int j=0;j<g0.N;j++) if(fabs(g0.Y[j])<ymin) lam00=max(lam00,lam[j]);
  double s0=ymin*ymin*sqrt(lam00),lmax=*max_element(lam.begin(),lam.end()),n0=log(s0),nS=log(3*sqrt(lmax)),ni=n0-6; int T=ceil((nS-ni)/dn)+1; V nn(T); for(int k=0;k<T;k++) nn[k]=ni+k*dn;
  int k1=round((n0-3-ni)/dn),k0=round((n0-ni)/dn),reg=max(1,(int)round(0.4/dn));
  vector<V> L(T),Al(T),G1(T),C(T),CL(T); vector<int> gi(T); V al(g0.N,1.0),g1=f1;
  gr.reserve(T/reg+5);
  for(int k=0;k<T;k++){ double s=exp(nn[k]),ds=k?s-exp(nn[k-1]):s;
    if(k%reg==0&&k){ const Grid&g=gr.back(); Grid h; h.f.push_back(g.f[0]); h.beg.push_back(0); // coarsen: cells narrower than l/60 are united
      for(int j=1;j<=g.N;j++){ double lo=sqrt(s/sqrt(lam[min(j,g.N-1)])); if(j==g.N){ if(g.f[j]-h.f.back()<0.5*lo/60&&h.f.size()>1){h.f.pop_back();h.beg.pop_back();} h.f.push_back(g.f[j]); } else if(g.f[j]-h.f.back()>=lo/60||g.f[j+1]-g.f[j]>=lo/60){ h.f.push_back(g.f[j]); h.beg.push_back(j);} }
      finish(h); gr.push_back(h); const Grid&a=gr[gr.size()-2],&b=gr.back(); restrict_(a,b,lam);restrict_(a,b,al);restrict_(a,b,g1); }
    const Grid&g=gr.back(); gi[k]=gr.size()-1; steplam(g,lam,ds); coef(lam,C[k],CL[k]); step(g,lam,CL[k],ds,al,0,0); step(g,lam,CL[k],ds,g1,0,0); L[k]=lam;Al[k]=al;G1[k]=g1; }
  double almax=0; for(int k=k1;k<T;k++) for(double x:Al[k]) almax=max(almax,x);
  vector<V> Qv(T); for(int k=0;k<T;k++){ Qv[k].resize(Al[k].size()); for(size_t j=0;j<Al[k].size();j++) Qv[k][j]=0.5*be1*pi1*G1[k][j]*G1[k][j]/Al[k][j]; }
  auto fwd=[&](int k,V&v,double Nn,const double*src){ double s=exp(nn[k]),ds=k?s-exp(nn[k-1]):s; if(k&&gi[k]!=gi[k-1]) restrict_(gr[gi[k-1]],gr[gi[k]],v); step(gr[gi[k]],L[k],CL[k],ds,v,Nn*ds/s,src); };
  #pragma omp parallel for schedule(dynamic)
  for(int i=0;i<M;i++){ V g=f2[i]; for(int k=0;k<T;k++){ fwd(k,g,0,0); for(size_t j=0;j<g.size();j++){ double x=0.5*be2/M*g[j]*g[j]/Al[k][j];
        #pragma omp atomic
        Qv[k][j]+=x; } } }
  auto Psi=[&](double p){ double x=fabs(p),v; if(x<=A) v=x; else if(x>=2*A) v=1.5*A; else {double z=(x-A)/A; v=A+0.5*A*(z+sin(PI*z)/PI);} return p<0?-v:v; };
  auto eta=[&](double u,double&d){ double x=fabs(u)/A1; if(x<=0.5){d=0;return 1.0;} if(x>=1){d=0;return 0.0;} double z=2*x-1; d=-PI*sin(PI*z)/A1*(u<0?-1:1); return 0.5*(1+cos(PI*z)); };
  vector<V> EU(T),ET(T); for(int k=0;k<T;k++){EU[k].assign(Al[k].size(),0);ET[k]=EU[k];} double umax=0,thmax=0; int bad=0;
  #pragma omp parallel for schedule(dynamic) reduction(max:umax,thmax) reduction(+:bad)
  for(int i=0;i<M;i++){ V g=f2[i],qb,qj; vector<V> pj(T),qq(T);
    for(int k=0;k<T;k++){ fwd(k,g,0,0); if(k<k1) continue; int N=g.size(); qj.resize(N); pj[k].resize(N); qq[k].resize(N);
      for(int j=0;j<N;j++){ double a=Al[k][j],z1=G1[k][j]/a,z2=g[j]/a; pj[k][j]=z1+z2; qj[j]=(clock==2)?Qv[k][j]:0.5*Qv[k][j]+bb*a*Phi(z1,z2); }
      if(k==k1) qb=qj; else fwd(k,qb,24,qj.data());
      for(int j=0;j<N;j++) qq[k][j]=qj[j]+qb[j]; }
    int N=Al[T-1].size(); V u(N,0.0),Vo(N,0.0),e,ap,am,R,F0,Th;
    for(int k=T-2;k>=k0;k--){ double ds=exp(nn[k+1])-exp(nn[k]); if(gi[k]!=gi[k+1]) prolong(gr[gi[k]],gr[gi[k+1]],Vo,u); const Grid&G=gr[gi[k]]; N=G.N; e.resize(N);ap.resize(N);am.resize(N);R.resize(N);F0.resize(N);Th.resize(N); bool ok=false; const V&l=L[k];
      for(int it=0;it<60;it++){
        for(int j=0;j<N;j++){ double de,et=eta(u[j],de),ps=Psi(pj[k][j]); F0[j]=(et*ps-pj[k][j])*Al[k][j]+0.5*kap*u[j]*qq[k][j]; Th[j]=de*ps*Al[k][j]+0.5*kap*qq[k][j]; }
        double fl=0; for(int j=0;j<N;j++){ double fr=0; if(j+1<N){ double d=ds/G.D[j]; fr=d*(C[k][j]*(u[j+1]-u[j])-CL[k][j]*(l[j+1]*F0[j+1]-l[j]*F0[j])); ap[j]=d*(C[k][j]-CL[k][j]*l[j]*Th[j]); am[j]=d*(C[k][j]-CL[k][j]*l[j+1]*Th[j+1]); }
          e[j]=G.W[j]*(1+Th[j]); R[j]=-(G.W[j]*(u[j]+F0[j]-Vo[j])-(fr-fl)); fl=fr; }
        solve(N,e,ap,am,R); double er=0; for(int j=0;j<N;j++){ u[j]+=R[j]; er=max(er,fabs(R[j])); } if(er<1e-9){ok=true;break;} }
      if(!ok) bad++;
      for(int j=0;j<N;j++){ double de,et=eta(u[j],de),ps=Psi(pj[k][j]); double f=(et*ps-pj[k][j])*Al[k][j]+0.5*kap*u[j]*qq[k][j]; Vo[j]=u[j]+f; umax=max(umax,fabs(u[j])); thmax=max(thmax,fabs(de*ps*Al[k][j]+0.5*kap*qq[k][j]));
        #pragma omp atomic
        EU[k][j]+=fabs(u[j])/M;
        #pragma omp atomic
        ET[k][j]+=fabs(Vo[j])/M; } } }
  double su=0,sy=0,sn=0,st=0,mid=0; for(int k=k0;k<T;k++) for(size_t j=0;j<EU[k].size();j++){ if(EU[k][j]>su){su=EU[k][j];sy=gr[gi[k]].Y[j];sn=nn[k];} st=max(st,ET[k][j]); }
  { const Grid&g=gr[gi[k0]]; for(int j=0;j<g.N;j++) if(fabs(g.Y[j])<=ymin) mid=max(mid,EU[k0][j]); }
  printf("K=%2d q0=%g mode=%d lam=%d kap=%.3g K1=%g A=%g clock=%d M=%d r=%d N=%d dn=%g eta1=%.4f eta2=%.4f(%.4f) eb2=%.4f | supE|u|=%.5f at y=%.1e n=%.1f /eb2=%.3f | E|u|(0,n0)=%.5f /eb2=%.3f | supE|T'|/eb2=%.3f | max|u|=%.3f maxTh=%.2f maxal=%.2f efolds=%.1f bad=%d\n",
    K,q0,mode,lt,kap,K1,A,clock,M,r,N0,dn,eta1,eta2,sup2,eb*eb,su,sy,sn,su/(eb*eb),mid,mid/(eb*eb),st/(eb*eb),umax,thmax,almax,nS-n0,bad);
}
