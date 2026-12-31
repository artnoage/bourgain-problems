// Second derivation: for the TRUE solution psi_E behind a random prefix of length x and a barrier of level m:
//  (1) pointwise |omega_m| <= rho_m F, F = 1 + rho_m^-2 + M sum 1/(rho_{i-1}rho_i)
//  (2) int_I F dE <= 4 + (4 pi/tau^2)(1+mM)      (3) int_I (R(x)/R(x+K^m))^{1/2} dE decays like q^{m/2} or faster
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <complex>
#include <algorithm>
#include <omp.h>
using namespace std; typedef complex<double> cd;
int main(int argc,char**argv){
  int K=atoi(argv[1]), m=atoi(argv[2]), x=atoi(argv[3]); double lam=atof(argv[4]); int type=atoi(argv[5]); double per=atof(argv[6]);
  double k1=0.6,k2=2.4; srand48(12345); vector<double> pre(x+1),V(m+1); vector<long long>g(m+1),y(m+1); 
  for(int n=1;n<=x;n++) pre[n]= type==0?0.0 : (type==1? lam*(drand48()<0.5?-1:1)*(drand48()<0.6?1:0) : lam);
  long long p=1; y[0]=0; for(int i=1;i<=m;i++){V[i]=drand48()<0.5?-lam:lam; long long q=p*K; g[i]=(i==1)?K:q-p; p=q;}
  double sigma=min(sin(k1),sin(k2)); double M=1+lam/sigma, tau=sqrt(1-max(fabs(cos(k1)),fabs(cos(k2))));
  long long L=x+p; long long n=(long long)(per*(k2-k1)*L/(2*M_PI))+4000; double h=(k2-k1)/n;
  double IF=0,Ihalf=0,Iom=0,I2=0,viol=0,bad=0;
  #pragma omp parallel for reduction(+:IF,Ihalf,Iom,I2,bad) reduction(max:viol) schedule(static)
  for(long long j=0;j<n;j++){ double k=k1+(j+0.5)*h, sk=sin(k), ck=cos(k), E=2*ck, dE=2*sk*h;
    double a=0,b=1; for(int s=1;s<=x;s++){ double c=(E-pre[s])*b-a; a=b;b=c; if((s&31)==0){double r=hypot(a,b); a/=r;b/=r;} }
    double r0=hypot(a,b); a/=r0;b/=r0; cd w=b-polar(1.0,-k)*a; double w0=abs(w); cd om(1,0); double rp=1,sum=0,rho=1;
    for(int i=1;i<=m;i++){ cd e=polar(1.0,fmod((double)g[i]*k,2*M_PI)); double v=V[i]/sk; cd z=e*w; w=z-v*z.imag(); z=e*om; om=z-v*z.imag(); rho=abs(w)/w0; sum+=1/(rp*rho); rp=rho; }
    double F=1+1/(rho*rho)+M*sum; viol=max(viol,abs(om)/(rho*F));
    // R at the end: zeta=psi(n+1)-e^{-ik}psi(n) => psi(n)=Im zeta/sin k, psi(n+1)=Re zeta + cos k psi(n)
    double q0=w.imag()/sk, q1=w.real()+ck*q0, R=hypot(q0,q1);
    IF+=F*dE; Ihalf+=dE/sqrt(R); Iom+=dE/abs(om); I2+=dE/(R*R); }
  printf("K=%d m=%d x=%d lam=%.2f prefix=%d: max |omega_m|/(rho_m F)=%.4f (<=1);  int F=%.3f <= %.1f;  int|om|^-1 dE=%.5f;  int (R(x)/R(x+K^m))^(1/2)=%.5f <= sqrt(prod)*c=%.4f;  int (R(x)/R)^2=%.3f <= 2pi\n",K,m,x,lam,type,viol,IF,4+4*M_PI/tau/tau*(1+m*M),Iom,Ihalf,sqrt(IF*Iom)*sqrt(sqrt(2.0)/tau),I2);
}
