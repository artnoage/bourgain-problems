// check of the identity  E_rho[ exp(-(E(Phi_t u)-E(u))) psi(Phi_t u) ] = E_rho[psi]  (Liouville + Gaussian density) for the Galerkin system
#include <complex>
#include <cstdio>
#include <cmath>
#include <vector>
#include <random>
#include <cstdlib>
#include <algorithm>
#include "pocketfft_hdronly.h"
typedef std::complex<double> cd; using std::vector;
int main(int argc,char**argv){
  int N=atoi(argv[1]); double M=atof(argv[2]),A=atof(argv[3]),b1=atof(argv[4]),b2=atof(argv[5]),T=atof(argv[6]); int ns=atoi(argv[7]);
  int L=6*N+2; auto good=[](int m){for(int p:{2,3,5})while(m%p==0)m/=p;return m==1;}; while(!good(L))L++;
  double S0=0,S0q=0,S1=0,S2=0,S2q=0,SE=0,SE2=0,S3=0,S3q=0; double psi0=0;
  #pragma omp parallel for reduction(+:S0,S0q,S1,S2,S2q,SE,SE2,S3,S3q) schedule(dynamic,64)
  for(int s=0;s<ns;s++){
    pocketfft::detail::pocketfft_c<double> plan(L); vector<cd> buf(L);
    std::mt19937_64 gen(1000003ULL*s+17); std::normal_distribution<double> nd(0,std::sqrt(0.5));
    vector<cd> u(2*N+1),k1(2*N+1),k2(2*N+1),v(2*N+1),ph(2*N+1); vector<double> wt(2*N+1);
    for(int n=-N;n<=N;n++){ double abar=A*std::pow(std::max(1,std::abs(n)),-M); wt[n+N]=1/abar; u[n+N]=std::sqrt(abar)*cd(nd(gen),nd(gen)); }
    double h=0.5/(2.0*N*N); long steps=(long)std::ceil(T/h); h=T/steps;
    for(int n=-N;n<=N;n++){ double th=double(n)*n*h/2; ph[n+N]=cd(cos(th),-sin(th)); }
    auto rhs=[&](const vector<cd>&z,vector<cd>&g){ std::fill(buf.begin(),buf.end(),cd(0,0)); for(int n=-N;n<=N;n++)buf[(n+L)%L]=z[n+N];
      plan.exec(reinterpret_cast<pocketfft::detail::cmplx<double>*>(buf.data()),1.0,false);
      for(int j=0;j<L;j++){double y=std::norm(buf[j]);buf[j]*=(b1+b2*y)*y;}
      plan.exec(reinterpret_cast<pocketfft::detail::cmplx<double>*>(buf.data()),1.0/L,true);
      for(int n=-N;n<=N;n++){cd z1=buf[(n+L)%L];g[n+N]=cd(z1.imag(),-z1.real());}};
    auto En=[&](const vector<cd>&z){double e=0;for(int i=0;i<=2*N;i++)e+=wt[i]*std::norm(z[i]);return e;};
    double E0=En(u);
    for(long st=0;st<steps;st++){ for(int i=0;i<=2*N;i++)u[i]*=ph[i]; rhs(u,k1); for(int i=0;i<=2*N;i++)v[i]=u[i]+0.5*h*k1[i]; rhs(v,k2); for(int i=0;i<=2*N;i++)u[i]+=h*k2[i]; for(int i=0;i<=2*N;i++)u[i]*=ph[i]; }
    double dE=En(u)-E0, w=std::exp(-dE);
    double psi=(std::norm(u[N+1])*wt[N+1]<0.5)?1:0;      // indicator of |u_1|^2/abar_1 < 1/2, rho-probability 1-e^{-1/2}
    S0+=w;S0q+=w*w;S1+=std::exp(dE)*0;S2+=w*psi;S2q+=w*w*psi;SE+=dE;SE2+=dE*dE;S3+=psi;S3q+=psi;
  }
  double m0=S0/ns,sd0=std::sqrt((S0q/ns-m0*m0)/ns),m2=S2/ns,sd2=std::sqrt((S2q/ns-m2*m2)/ns);
  printf("N=%d M=%g A=%g b=(%g,%g) T=%g ns=%d: mean dE=%.4f rms dE=%.4f | E[exp(-dE)]=%.5f +- %.5f (exact 1) | E[exp(-dE) 1{|u_1(T)|^2<abar_1/2}]=%.5f +- %.5f (exact %.5f), without weight %.5f\n",N,M,A,b1,b2,T,ns,SE/ns,std::sqrt(SE2/ns),m0,sd0,m2,sd2,1-std::exp(-0.5),S3/ns);
}
