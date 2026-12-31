// Lemma 4.4: integrals I_i = int_{k1}^{k2} dk/|omega_i(k)|, i=0..m, and sup |omega_i'|/|omega_i| / g_i
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <complex>
#include <algorithm>
#include <omp.h>
using namespace std; typedef complex<double> cd;
double Phi(double v){int n=4000;double s=0;for(int j=0;j<n;j++){double t=2*M_PI*(j+0.5)/n;double x=cos(t)-v*sin(t),y=sin(t);s+=1/sqrt(x*x+y*y);}return s/n;}
int main(int argc,char**argv){
  int K=atoi(argv[1]), m=atoi(argv[2]); double k1=atof(argv[3]),k2=atof(argv[4]); double c0=atof(argv[5]),C0=atof(argv[6]); unsigned seed=atoi(argv[7]); double per=atof(argv[8]);
  srand48(seed); vector<double>V(m+1); vector<long long> g(m+1); long long p=1;
  for(int i=1;i<=m;i++){double a=c0+(C0-c0)*drand48(); V[i]=(drand48()<0.5?-a:a); long long q=p*K; g[i]=(i==1)?K:q-p; p=q;}
  double r=0.5*min(1.0,M_PI-k2); double sigma=1; for(int j=0;j<=10000;j++) sigma=min(sigma,sin(k1+(k2+r-k1)*j/10000));
  double vs=C0/sigma, D=C0/sigma/sigma, M=1+vs; double q0=0; for(int j=0;j<=400;j++) q0=max(q0,Phi(c0+(vs-c0)*j/400)); double q=(1+q0)/2;
  double eps=6*M*M/K, eta=8*M_PI*D/K;
  long long n=(long long)(per*(k2-k1)*g[m]/(2*M_PI))+2000; double h=(k2-k1)/n;
  vector<double>S(m+1,0.0),DD(m+1,0.0);
  #pragma omp parallel
  { vector<double>s(m+1,0.0),d(m+1,0.0);
    #pragma omp for schedule(static)
    for(long long j=0;j<n;j++){ double k=k1+(j+0.5)*h, sk=sin(k), ck=cos(k); cd w(1,0), dw(0,0); s[0]+=1;
      for(int i=1;i<=m;i++){ double ph=fmod((double)g[i]*k,2*M_PI); cd e=polar(1.0,ph); cd xi=e*w, dxi=e*(cd(0,(double)g[i])*w+dw); double v=V[i]/sk, dv=-V[i]*ck/(sk*sk);
        w=xi-v*xi.imag(); dw=dxi-v*dxi.imag()-dv*xi.imag(); double a=abs(w); s[i]+=1/a; d[i]=max(d[i],abs(dw)/a/(double)g[i]); } }
    #pragma omp critical
    for(int i=0;i<=m;i++){S[i]+=s[i]*h; DD[i]=max(DD[i],d[i]);}
  }
  printf("K=%d m=%d k in[%.2f,%.2f] c0=%.2f C0=%.2f  sigma=%.3f M=%.3f D=%.3f q0=%.5f q=%.5f eps=%.3f M*eta=%.3f samples=%lld\n",K,m,k1,k2,c0,C0,sigma,M,D,q0,q,eps,M*eta,n);
  for(int i=0;i<=m;i++) printf("  i=%d V=%6.3f I_i=%.8f  I_i/I_{i-1}=%.6f  pi q^i=%.6f  ok=%d   sup|w'/w|/g_i=%.3f (bound 3M^2=%.2f)\n",i,V[i],S[i],i?S[i]/S[i-1]:1.0,M_PI*pow(q,i),S[i]<=M_PI*pow(q,i),DD[i],3*M*M);
}
