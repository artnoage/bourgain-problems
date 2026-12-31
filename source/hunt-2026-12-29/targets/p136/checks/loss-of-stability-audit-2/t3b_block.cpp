// Own test 3 (auditor 2): one block of Section 6 with k absorbers (k=0: no absorber), all M pulses present all the time.
// System (1) in the variables y=z_1, v_p=n_p^s z_{n_p}, u_n=n^s z_n with the true weights n^{2s}, a_n=afac*n^{2s'}.
// omega_*=m^{2s+2}, Lambda=Lfac*m^{2s+4}, tau=8/(mu Lambda), mu=m^{-1/4} as in the text. eps*P is a free parameter, fixed by M.
// Integrator: 12-stage Gauss-Legendre collocation (order 24) in the rotating frame, nsub steps per segment.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <random>
#include <string>
#include <algorithm>
#include <map>
using namespace std;
typedef complex<double> C;
typedef long double LD;
static const int S=12;
static double gc[S], gb[S], gA[S][S];
static LD legendre(int n, LD x){ if(n<0) return 0; LD p0=1,p1=x; if(n==0) return 1; for(int j=2;j<=n;j++){LD p2=((2*j-1)*x*p1-(j-1)*p0)/j;p0=p1;p1=p2;} return p1; }
static void gauss(){
  LD x[S],w[S];
  for(int i=0;i<S;i++){ LD z=cosl(M_PIl*(i+0.75L)/(S+0.5L)); for(int it=0;it<100;it++){ LD p=legendre(S,z),q=legendre(S-1,z); LD dp=S*(z*p-q)/(z*z-1); LD dz=p/dp; z-=dz; if(fabsl(dz)<1e-19L) break;}
    LD p=legendre(S,z),q=legendre(S-1,z); LD dp=S*(z*p-q)/(z*z-1); x[i]=z; w[i]=2/((1-z*z)*dp*dp); }
  for(int j=0;j<S;j++){ gc[j]=(double)((1+x[j])/2); gb[j]=(double)(w[j]/2);
    for(int l=0;l<S;l++){ LD a=0; for(int n=0;n<S;n++){ LD I = n==0 ? (1+x[j])/2 : (legendre(n+1,x[j])-legendre(n-1,x[j]))/(2*(2*n+1)); a+=(2*n+1)*(w[l]/2)*legendre(n,x[l])*I; } gA[j][l]=(double)a; } }
}
int m=81,k=3,D=40,M=300,nsub=12; double s=0.25,sp=0.1,R=1,lam1=0.3,afac=1,Lfac=1,ofac=1; int seed=1; double bfac=1;
double mu,Lam,tau,oms,r,sig0,beta_,epsP;
vector<double> nu,lam,an,w2G,lamN,anN,w2N; // clock: nu, lambda_n, a_n n^{-2s}, n^{2s}; absorbers likewise
vector<double> cr,ci,th,thp,bb; int npul=0;
vector<double> qr,qi,Ell,wq;
struct St{ C y; vector<C> v,u; };
static double a1(){return afac;}
// rhs: k0,h,kn
static void force(const St&z,C&k0,vector<C>&h,vector<C>&kn){
  const int mm=m; double ir2=1/(r*r);
  static vector<double> ur,ui,kr,kii; ur.resize(m);ui.resize(m);kr.assign(m,0);kii.assign(m,0);
  for(int n=0;n<m;n++){ur[n]=z.u[n].real();ui[n]=z.u[n].imag();}
  k0=0; for(int p=0;p<k;p++) h[p]=0;
  for(int i=0;i<npul;i++){
    const double*a=&cr[(size_t)i*mm],*b=&ci[(size_t)i*mm]; double sr=0,si=0;
    #pragma omp simd reduction(+:sr,si)
    for(int n=0;n<mm;n++){ sr+=ur[n]*a[n]+ui[n]*b[n]; si+=ui[n]*a[n]-ur[n]*b[n]; }
    sr*=ir2; si*=ir2; qr[i]=sr; qi[i]=si; double q2=sr*sr+si*si;
    double l=imag(polar(1.0,th[i])*z.y); for(int p=0;p<k;p++) l+=bb[i*k+p]*imag(polar(1.0,thp[i*k+p])*z.v[p]);
    Ell[i]=l; double g=pow(q2,D/2-1); wq[i]=g*q2;
    if(g<1e-40) continue;
    k0+=g*q2*polar(1.0,-th[i]); for(int p=0;p<k;p++) h[p]+=g*q2*bb[i*k+p]*polar(1.0,-thp[i*k+p]);
    double fr=g*l*sr, fi=g*l*si; double*pr=kr.data(),*pi=kii.data();
    #pragma omp simd
    for(int n=0;n<mm;n++){ pr[n]+=fr*a[n]-fi*b[n]; pi[n]+=fr*b[n]+fi*a[n]; }
  }
  k0*=epsP/2; for(int p=0;p<k;p++) h[p]*=epsP/2*w2N[p];
  for(int n=0;n<m;n++) kn[n]=C(0,-1)*epsP*(D/2.0)*w2G[n]*ir2*C(kr[n],kii[n]);
}
static double energyH(const St&z){ // H(I)+eps F
  long double e=lam1*norm(z.y)+0.5L*a1()*norm(z.y)*norm(z.y);
  for(int p=0;p<k;p++){ long double I=norm(z.v[p])/w2N[p]; e+=lamN[p]*I+0.5L*anN[p]*w2N[p]*w2N[p]*0+0.5L*(anN[p]*w2N[p])*I*I; }
  for(int n=0;n<m;n++){ long double I=norm(z.u[n])/w2G[n]; e+=lam[n]*I+0.5L*(an[n]*w2G[n])*I*I; }
  C k0; vector<C> h(k),kn(m); force(z,k0,h,kn); long double F=0; for(int i=0;i<npul;i++) F+=wq[i]*Ell[i];
  return (double)(e+epsP*F);
}
struct Diag{ double ell=0,elledge=0,qK=0,kn=0,J=0,phi=0,rhoinc=0,rp=0,offq=0,ellother=0,fdiff=0,hp=0; } dg;
static C Kf(double t){ C x=0; for(int n=0;n<m;n++) x+=polar(1.0,-nu[n]*t); return x/(double)m; }
int main(int argc,char**argv){
  map<string,string> o; for(int i=1;i<argc;i++){string a=argv[i];auto e=a.find('=');o[a.substr(0,e)]=a.substr(e+1);}
  auto gd=[&](const char*n,double&x){if(o.count(n))x=atof(o[n].c_str());}; auto gi=[&](const char*n,int&x){if(o.count(n))x=atoi(o[n].c_str());};
  gi("m",m);gi("k",k);gi("D",D);gi("M",M);gi("nsub",nsub);gi("seed",seed);gd("s",s);gd("sp",sp);gd("R",R);gd("lam1",lam1);gd("afac",afac);gd("Lfac",Lfac);gd("ofac",ofac);gd("bfac",bfac);
  double mufix=0; gd("mu",mufix); int full=1; gi("full",full);
  gauss();
  mu=mufix>0?mufix:pow(m,-0.25); Lam=Lfac*pow(m,2*s+4); oms=ofac*pow(m,2*s+2); tau=8/(mu*Lam); r=R/4; sig0=r/sqrt(m); beta_=k?r/sqrt(k):0;
  double Om=fabs(lam1)+a1()*R*R+1;
  // clock frequencies: random, seed search until |K|<=mu on [tau/2,(M+1)tau]
  double Kmax=1; int tries=0; nu.resize(m);
  for(;tries<(o.count("nufile")?0:3000);tries++){ mt19937_64 g(seed+1000003ull*tries); uniform_real_distribution<double> U(Lam,2*Lam); for(auto&x:nu)x=U(g);
    Kmax=0; double dt=0.1/Lam; long N=(long)(((M+1)*tau-tau/2)/dt); vector<C> ph(m),st(m); for(int n=0;n<m;n++){ph[n]=polar(1.0,-nu[n]*tau/2);st[n]=polar(1.0,-nu[n]*dt);}
    for(long j=0;j<=N;j++){ C x=0; for(int n=0;n<m;n++){x+=ph[n];ph[n]*=st[n];} Kmax=max(Kmax,abs(x)/m); if(Kmax>mu) break; }
    if(Kmax<=mu) break; }
  if(o.count("nufile")){ FILE*f=fopen(o["nufile"].c_str(),"r"); for(int n=0;n<m;n++) if(fscanf(f,"%lf",&nu[n])!=1) return 1; fclose(f); }
  lam.resize(m);an.resize(m);w2G.resize(m);lamN.resize(k);anN.resize(k);w2N.resize(k);
  for(int n=0;n<m;n++){ double N=2*m+n; w2G[n]=pow(N,2*s); an[n]=afac*pow(N,2*sp-2*s); lam[n]=nu[n]-an[n]*sig0*sig0; }
  for(int p=0;p<k;p++){ double N=3*m+p; w2N[p]=pow(N,2*s); anN[p]=afac*pow(N,2*sp-2*s); lamN[p]=(p+1)*oms; }
  double I=0; {int NN=4000; for(int j=0;j<NN;j++){ for(int l=0;l<S;l++){ double t=-tau/2+tau*(j+gc[l])/NN; I+=gb[l]*tau/NN*pow(abs(Kf(t)),D);} }}
  epsP=R/(M*I); if(o.count("epsP")) epsP=atof(o["epsP"].c_str()); double gam=epsP/2*I;
  printf("m=%d k=%d D=%d M=%d s=%g s'=%g R=%g lam1=%g afac=%g | mu=%.4g Kmax(offpeak)=%.4g (tries %d) om*=%.4g Lam=%.4g tau=%.4g k om* tau=%.3g 1/m=%.3g epsP=%.4g gamma/R=%.4g gamma/(epsP tau/2)=%.3g\n",m,k,D,M,s,sp,R,lam1,afac,mu,Kmax,tries,oms,Lam,tau,k*oms*tau,1.0/m,epsP,gam/R,gam/(epsP*tau/2));
  cr.assign((size_t)M*m,0);ci.assign((size_t)M*m,0);th.assign(M,0);thp.assign(M*max(k,1),0);bb.assign(M*max(k,1),0);qr.assign(M,0);qi.assign(M,0);Ell.assign(M,0);wq.assign(M,0);
  double bmax=0,chimax=0;
  auto centre=[&](int i,const St&z){
    double w0=lam1+a1()*norm(z.y); vector<double> wp(k); for(int p=0;p<k;p++) wp[p]=lamN[p]+anN[p]*norm(z.v[p]);
    th[i]=-arg(z.y)+w0*tau/2; for(int p=0;p<k;p++){ thp[i*k+p]=-arg(z.v[p])+wp[p]*tau/2; double chi=-1; for(int q=0;q<k;q++) if(q!=p) chi*=(wp[q]*wp[q]-w0*w0)/(wp[q]*wp[q]-wp[p]*wp[p]);
      chimax=max(chimax,fabs(chi)); bb[i*k+p]=bfac*chi*abs(z.y)*w0/(abs(z.v[p])*wp[p]); bmax=max(bmax,fabs(bb[i*k+p])); }
    for(int n=0;n<m;n++){ C c=z.u[n]*polar(1.0,-(lam[n]+an[n]*norm(z.u[n]))*tau/2); cr[(size_t)i*m+n]=c.real(); ci[(size_t)i*m+n]=c.imag(); } };
  auto step=[&](St&z,double H,double t0,int iseg,bool diag){
    int dim=1+k+m; vector<double> om(dim); om[0]=lam1+a1()*norm(z.y); for(int p=0;p<k;p++) om[1+p]=lamN[p]+anN[p]*norm(z.v[p]); for(int n=0;n<m;n++) om[1+k+n]=lam[n]+an[n]*norm(z.u[n]);
    vector<C> z0(dim); z0[0]=z.y; for(int p=0;p<k;p++) z0[1+p]=z.v[p]; for(int n=0;n<m;n++) z0[1+k+n]=z.u[n];
    static vector<C> g[S],Z[S]; static St w; w.v.resize(k); w.u.resize(m); vector<C> h(k),kn(m); C k0;
    for(int j=0;j<S;j++){ g[j].assign(dim,0); Z[j]=z0; }
    for(int it=0;it<40;it++){ double ch=0;
      for(int j=0;j<S;j++){ double t=gc[j]*H; w.y=Z[j][0]*polar(1.0,-om[0]*t); for(int p=0;p<k;p++) w.v[p]=Z[j][1+p]*polar(1.0,-om[1+p]*t); for(int n=0;n<m;n++) w.u[n]=Z[j][1+k+n]*polar(1.0,-om[1+k+n]*t);
        force(w,k0,h,kn);
        g[j][0]=polar(1.0,om[0]*t)*(C(0,-1)*(a1()*norm(w.y)+lam1-om[0])*w.y+k0);
        for(int p=0;p<k;p++) g[j][1+p]=polar(1.0,om[1+p]*t)*(C(0,-1)*(anN[p]*(norm(w.v[p])-norm(z.v[p])))*w.v[p]+h[p]);
        for(int n=0;n<m;n++) g[j][1+k+n]=polar(1.0,om[1+k+n]*t)*(C(0,-1)*(an[n]*(norm(w.u[n])-norm(z.u[n])))*w.u[n]+kn[n]); }
      for(int j=0;j<S;j++) for(int d=0;d<dim;d++){ C a=z0[d]; for(int l=0;l<S;l++) a+=H*gA[j][l]*g[l][d]; ch=max(ch,abs(a-Z[j][d])); Z[j][d]=a; }
      if(ch<1e-17||(it>5&&ch<3e-16)) break; }
    if(diag) for(int j=0;j<S;j++){ double t=gc[j]*H; w.y=Z[j][0]*polar(1.0,-om[0]*t); for(int p=0;p<k;p++) w.v[p]=Z[j][1+p]*polar(1.0,-om[1+p]*t); for(int n=0;n<m;n++) w.u[n]=Z[j][1+k+n]*polar(1.0,-om[1+k+n]*t);
        force(w,k0,h,kn); double x=t0+t-(iseg+0.5)*tau; dg.ell=max(dg.ell,fabs(Ell[iseg])); dg.qK=max(dg.qK,abs(C(qr[iseg],qi[iseg])-Kf(x)));
        for(int i=0;i<npul;i++) if(i!=iseg){ dg.offq=max(dg.offq,hypot(qr[i],qi[i])); dg.ellother=max(dg.ellother,fabs(Ell[i])); }
        for(int n=0;n<m;n++){ dg.kn=max(dg.kn,abs(kn[n])/sig0); dg.J=max(dg.J,fabs(norm(w.u[n])/(sig0*sig0)-1)); double tt=t0+t; C e=w.u[n]*polar(1.0,fmod(nu[n]*tt,2*M_PI)); dg.phi=max(dg.phi,fabs(arg(e))); }
        for(int p=0;p<k;p++){ dg.rp=max(dg.rp,fabs(abs(w.v[p])-beta_)); dg.hp=max(dg.hp,abs(h[p])); } }
    C a=0; auto fin=[&](int d){ C a=z0[d]; for(int l=0;l<S;l++) a+=H*gb[l]*g[l][d]; return a*polar(1.0,-om[d]*H); };
    z.y=fin(0); for(int p=0;p<k;p++) z.v[p]=fin(1+p); for(int n=0;n<m;n++) z.u[n]=fin(1+k+n); };
  St x0; x0.y=R/4; x0.v.assign(k,C(beta_)); x0.u.assign(m,C(sig0));
  // pass 1: centres along the orbit (pulse i is added at time i tau: later pulses missing)
  St z=x0; vector<St> xs(M+1); xs[0]=x0; for(int i=0;i<M;i++){ centre(i,z); npul=i+1; for(int j=0;j<nsub;j++) step(z,tau/nsub,i*tau+j*tau/nsub,i,false); xs[i+1]=z; }
  printf("  pass 1: |y|/R 0.25 -> %.8f (0.75 + rounding predicted: %.8f)\n",abs(z.y)/R,0.25+M*gam/R);
  auto dist=[&](const St&a,const St&b){ double d=abs(a.y-b.y); for(int p=0;p<k;p++) d=max(d,abs(a.v[p]-b.v[p])); double e=0; for(int n=0;n<m;n++) e+=norm(a.u[n]-b.u[n]); return max(d,sqrt(e)); };
  // pass 2: Phi: centres from the states of pass 1, all pulses present; fixed point defect and diagnostics along the autonomous orbit
  npul=M; double E0=energyH(x0); double Ek0=lam1*norm(x0.y)+0.5*a1()*norm(x0.y)*norm(x0.y); z=x0; double defect=0,maxinc=0,maxrpinc=0; double maxz=0; double rpbox=0,rhobox=0;
  for(int i=0;i<M;i++){ double y0=abs(z.y); vector<double> v0(k); for(int p=0;p<k;p++) v0[p]=abs(z.v[p]);
    for(int j=0;j<nsub;j++) step(z,tau/nsub,i*tau+j*tau/nsub,i,true); defect=max(defect,dist(z,xs[i+1])); maxinc=max(maxinc,fabs(abs(z.y)-y0-gam)/gam); for(int p=0;p<k;p++){ maxrpinc=max(maxrpinc,fabs(abs(z.v[p])-v0[p])/(gam)); rpbox=max(rpbox,fabs(abs(z.v[p])-beta_)/((i+1)*gam)); }
    rhobox=max(rhobox,fabs(abs(z.y)-R/4-(i+1)*gam)/((i+1)*gam));
    double nn=norm(z.y); for(auto&c:z.v) nn+=norm(c); for(auto&c:z.u) nn+=norm(c); maxz=max(maxz,nn); }
  double E1=energyH(z),Ek1=lam1*norm(z.y)+0.5*a1()*norm(z.y)*norm(z.y);
  double C3=14*Om+4*a1()*R*R+2,C2=3*C3/(r*r); double w4=pow(4.0*m,2*s); double eta=C2*epsP*epsP*D*w4*tau*tau; double bstar=24*Om*sqrt((double)max(k,1))/oms;
  printf("  pass 2 (autonomous, all pulses, start at time 0): |y|/R -> %.8f, max |z|_s^2/R^2 = %.5f, fixed point defect max_i |x_(i+1)-Phi| = %.2e, energy: H+epsF changes by %.2e, energy of mode 1 by %.4e\n",abs(z.y)/R,maxz/(R*R),defect,E1-E0,Ek1-Ek0);
  double T=M*tau;
  printf("  (d') max|l_i|/(epsP tau^2) = %.4g  [C_3=%.4g];  max|l_i|/tau = %.4g;  |l_i'| other = %.3g\n",dg.ell/(epsP*tau*tau),C3,dg.ell/tau,dg.ellother);
  printf("  (a') m*max|q_i-K| = %.3g [3];  offpeak |q_i'| max = %.4g [mu=%.3g, 2mu]\n",dg.qK*m,dg.offq,mu);
  printf("  (e') max|k_n|/(eta sig0) = %.3g [1];  J: max|J/sig0^2-1| = %.3e [box 4 eta T=%.3e; 1/(4m)=%.3e];  phi: max = %.3e [box %.3e]\n",dg.kn/eta,dg.J,4*eta*T,0.25/m,dg.phi,2*eta*(1+2*r*r*T)*T);
  printf("  (f') max |inc rho - gamma|/gamma = %.3e; rho box ratio %.3e [0.01];  absorbers: max inc/gamma*m = %.3g [2], box |rho_p-beta| m/(i gamma) = %.3g [2], max|rho_p-beta|/beta = %.3g\n",maxinc,rhobox,maxrpinc*m,rpbox*m,k?dg.rp/beta_:0.0);
  printf("  b: max|b_ip| = %.4g [b_*=%.4g], max|chi| = %.4g [3], (4m)^(2s) b_* m = %.3g\n",bmax,bstar,chimax,w4*bstar*m);
  return 0;
}
