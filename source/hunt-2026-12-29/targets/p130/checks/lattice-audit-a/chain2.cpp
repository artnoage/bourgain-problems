// Sanity check for Theorem 1: d=1, r=2, V=0, b=1, P=(1/9) sum |q_{j+1}-q_j|^6, sites |j|<=n.
// Scaled variables q=A^{1/2} z, tau=A t:  i z' = |z|^2 z + (A/3) sum_{k=j+-1} |z_j-z_k|^4 (z_j-z_k).
// Symplectic splitting with exact sub-flows, 6th order (Yoshida, solution A).
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
typedef std::complex<double> cd;
static inline cd rot(double p){ return cd(std::cos(p), -std::sin(p)); }
struct Sys {
  int m; double A; std::vector<cd> z;
  void onsite(double h){ for(int j=0;j<m;j++) z[j]*=rot(h*std::norm(z[j])); }
  void bond(int j,double h){ cd s=0.5*(z[j]+z[j+1]), D=z[j]-z[j+1]; double n=std::norm(D); D*=rot(h*(2.0/3.0)*A*n*n); z[j]=s+0.5*D; z[j+1]=s-0.5*D; }
  void S2(double h){
    onsite(h/2);
    for(int j=0;j+1<m;j+=2) bond(j,h/2);
    for(int j=1;j+1<m;j+=2) bond(j,h);
    for(int j=0;j+1<m;j+=2) bond(j,h/2);
    onsite(h/2);
  }
  double energy() const { double e=0; for(int j=0;j<m;j++){ double n=std::norm(z[j]); e+=0.5*n*n; }
    for(int j=0;j+1<m;j++){ double n=std::norm(z[j]-z[j+1]); e+=A/9*n*n*n; } return e; }
};
int main(int argc,char**argv){
  double A=atof(argv[1]), M=atof(argv[2]); int n=atoi(argv[3]); long seed=atol(argv[4]); double T=atof(argv[5]), dt=atof(argv[6]);
  const double w1=-1.17767998417887,w2=0.235573213359357,w3=0.784513610477560,w0=1-2*(w1+w2+w3);
  const double c[7]={w3,w2,w1,w0,w1,w2,w3};
  int m=2*n+1; Sys s; s.m=m; s.A=A; s.z.resize(m);
  std::mt19937_64 g(seed); std::normal_distribution<double> N(0,std::sqrt(0.5));
  for(int j=0;j<m;j++){ double w=std::max(1,std::abs(j-n)); double re=N(g), im=N(g); s.z[j]=std::pow(w,-M/2)*cd(re,im); }
  std::vector<double> I0(m),dmax(m,0.0),ph(m,0.0),lo(m,0.0),hi(m,0.0),f1(m,0.0),f2(m,0.0); std::vector<cd> prev=s.z;
  for(int j=0;j<m;j++) I0[j]=std::norm(s.z[j]);
  double E0=s.energy(), n0=0; for(double x:I0) n0+=x;
  long K=2*(long)(T/dt/2), H=K/2; double W=0;
  for(long k=0;k<H;k++){ double x=(k+0.5)/H; W+=std::exp(-1/(x*(1-x))); }
  for(long k=0;k<K;k++){
    for(int i=0;i<7;i++) s.S2(c[i]*dt);
    double x=((k%H)+0.5)/H, w=std::exp(-1/(x*(1-x)))/W;
    for(int j=0;j<m;j++){
      double r=std::fabs(std::norm(s.z[j])/I0[j]-1); if(r>dmax[j]) dmax[j]=r;
      double inc=-std::arg(s.z[j]*std::conj(prev[j])); ph[j]+=inc; (k<H?f1:f2)[j]+=w*inc/dt;
    }
    for(int j=0;j+1<m;j++){ double p=ph[j+1]-ph[j]; if(p<lo[j]) lo[j]=p; if(p>hi[j]) hi[j]=p; }
    prev=s.z;
  }
  double sum=0,mx=0,sw=0,dr=0; int lock=0; for(int j=0;j<m;j++){ sum+=dmax[j]; mx=std::max(mx,dmax[j]); sw+=std::fabs(f1[j]-I0[j])/I0[j]; dr=std::max(dr,std::fabs(f1[j]-f2[j])/I0[j]); }
  for(int j=0;j+1<m;j++) if(hi[j]-lo[j]<2*M_PI){ lock++; printf("L %d ",j-n);} 
  double n1=0; for(int j=0;j<m;j++) n1+=std::norm(s.z[j]);
  double turns=1e300; for(int j=0;j<m;j++) turns=std::min(turns,std::fabs(ph[j])/(2*M_PI));
  if(argc>7){ for(int j=0;j<m;j++) printf("  site %d x2=%.4g I0=%.4e delta=%.3e f1/I0-1=%.3e drift=%.1e  turns=%.1f\n",j-n,I0[j]*std::pow(std::max(1,std::abs(j-n)),M),I0[j],dmax[j],f1[j]/I0[j]-1,(f1[j]-f2[j])/I0[j],ph[j]/(2*M_PI)); }
  printf("A=%g M=%g n=%d seed=%ld sum_delta=%.4e max_delta=%.4e sum_dw=%.4e max_drift=%.2e locked=%d minturns=%.0f dE/E=%.1e dN/N=%.1e\n",A,M,n,seed,sum,mx,sw,dr,lock,turns,(s.energy()-E0)/E0,(n1-n0)/n0);
}
