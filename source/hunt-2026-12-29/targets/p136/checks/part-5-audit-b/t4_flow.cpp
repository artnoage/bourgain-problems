// Floating point test (not a proof): the confinement of 30.1 for the system  dz/dt = X_{eta h_0 + eta^2 h_1^0 + eta^3 h_2}.
// (Lambda commutes with all terms and is dropped; this does not change the actions.)
// Octet (31.x) of Prop. 26.1(i) in d=2: n = {0, 2e2, e1+e2, e1+e2}, m = {e2, e2, e1, e1+2e2}; harmonic kappa on 6 modes,
// plus the six-index harmonic of (26.6) on six other modes, multiplied by |z_l|^2.
// h_1^0 = random cubic function of the actions, h_2 = Re-type terms with coefficients of size 1..3.
// (A) resonant actions kappa.J(0)=0 : change of J  ~ C eta          (30.3 allows r_0=C eta^{1/2-}, second derivation: C eta)
// (B) non-resonant actions          : change of J  ~ C eta^2
#include <cstdio>
#include <cmath>
#include <complex>
#include <vector>
#include <random>
using namespace std; typedef complex<double> cd; typedef vector<cd> V;
const int n=12; double lam=-1.3; double h1c[n][n][n];
int kapA[n]={-1,-1,-2,2,1,1,0,0,0,0,0,0};       // 0,2e2,(1,1)x2 -> e2 x2, e1, (1,2)
int kapB[n]={0,0,0,0,0,0,-1,-1,-1,1,1,1};       // sextuple (26.6)
cd cA(2.1,0.7), cB(-1.2,1.9);
// monomial with harmonic kappa: prod z^{(-kappa)_+} zbar^{(kappa)_+}
void add(const V&z,const int*k,cd c,double fac,const double*w,V&g){ // g += dH/dzbar, H = fac*(sum w_l|z_l|^2)*2Re(c*mono)
  cd m=c; for(int i=0;i<n;i++){ for(int a=0;a<-k[i];a++) m*=z[i]; for(int a=0;a<k[i];a++) m*=conj(z[i]); }
  double s=0; for(int i=0;i<n;i++) s+=w[i]*norm(z[i]);
  if(!w[n]) {} double S=w[n]>0?1.0:s;
  for(int i=0;i<n;i++){ if(k[i]>0){ cd q=c*double(k[i]); for(int j=0;j<n;j++){ int p=k[j]>0?k[j]-(j==i):0; for(int a=0;a<p;a++) q*=conj(z[j]); for(int a=0;a<-k[j];a++) q*=z[j]; } g[i]+=fac*S*q; }
    if(k[i]<0){ cd q=conj(c)*double(-k[i]); for(int j=0;j<n;j++){ int p=k[j]<0?-k[j]-(j==i):0; for(int a=0;a<p;a++) q*=conj(z[j]); for(int a=0;a<k[j];a++) q*=z[j]; } g[i]+=fac*S*q; }
    if(w[n]<=0) g[i]+=fac*w[i]*z[i]*2.0*real(m); } }
double W1[n+1],W2[n+1]; double eta;
V rhs(const V&z){ V g(n,cd(0)); double M=0,J[n]; for(int i=0;i<n;i++){J[i]=norm(z[i]);M+=J[i];}
  for(int i=0;i<n;i++) g[i]+=eta*lam*(2*M-J[i])*z[i];
  for(int i=0;i<n;i++){ double s=0; for(int j=0;j<n;j++)for(int k=0;k<n;k++) s+=(h1c[i][j][k]+h1c[j][i][k]+h1c[j][k][i])*J[j]*J[k]; g[i]+=eta*eta*s*z[i]; }
  add(z,kapA,cA,eta*eta*eta,W1,g); add(z,kapB,cB,eta*eta*eta,W2,g);
  for(auto&x:g) x*=cd(0,-1); return g; }
int main(){ mt19937 R(7); uniform_real_distribution<double> U(0,1);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++) h1c[i][j][k]=(2*U(R)-1)*0.4;
  for(int i=0;i<n;i++){W1[i]=0;W2[i]=2*U(R)-1;} W1[n]=1; W2[n]=0;
  double prevA=0,prevB=0;
  for(double e:{0.08,0.04,0.02}){ eta=e; double worst[2]={0,0};
    for(int c=0;c<2;c++) for(int tr=0;tr<3;tr++){ V z(n); mt19937 Q(100+tr); double J[n]; for(int i=0;i<n;i++) J[i]=0.3+0.7*U(Q);
        // project J to kappa.J=0 for both harmonics, or put it away from the resonance
        for(const int*k:{(const int*)kapA,(const int*)kapB}){ double s=0,q=0; for(int i=0;i<n;i++){s+=k[i]*J[i];q+=k[i]*k[i];} double target=c==0?0:0.45; for(int i=0;i<n;i++) J[i]-=(s-target)/q*k[i]; }
        bool ok=true; for(int i=0;i<n;i++) if(J[i]<=0) ok=false; if(!ok) {continue;}
        for(int i=0;i<n;i++) z[i]=polar(sqrt(J[i]),6.283185*U(Q));
        double T=4/(eta*eta*eta), dt=0.05/(eta*20); long N=lround(T/dt); double mx=0;
        for(long it=0;it<N;it++){ V k1=rhs(z),y(n); for(int i=0;i<n;i++) y[i]=z[i]+dt/2*k1[i]; V k2=rhs(y); for(int i=0;i<n;i++) y[i]=z[i]+dt/2*k2[i]; V k3=rhs(y); for(int i=0;i<n;i++) y[i]=z[i]+dt*k3[i]; V k4=rhs(y);
          for(int i=0;i<n;i++) z[i]+=dt/6*(k1[i]+2.0*k2[i]+2.0*k3[i]+k4[i]); double s=0; for(int i=0;i<n;i++) s+=pow(norm(z[i])-J[i],2); mx=max(mx,sqrt(s)); }
        worst[c]=max(worst[c],mx); }
    printf("eta=%.3f  T=4 eta^-3: max|J(t)-J(0)|  resonant %.5f (/eta %.3f)   non-resonant %.6f (/eta^2 %.3f)\n",eta,worst[0],worst[0]/eta,worst[1],worst[1]/eta/eta); fflush(stdout); }
}
