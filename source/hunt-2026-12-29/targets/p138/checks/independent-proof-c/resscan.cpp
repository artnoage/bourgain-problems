// Truncated NLS i u_t = -u_xx + Pi_N( (b|u|^2 + c|u|^4) u ), modes |n|<=N, data from rho_N, a_n = exp(-2 lam0 - 2|n|^theta).
// Gauss-Legendre 6th order in the interaction picture (symplectic, conserves M), alias-free quadrature.
// Output: sup_{0<=t<=T} (E(t)-E(0)) and relative action changes.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <complex>
#include <algorithm>
#include <thread>
#include <mutex>
using namespace std; typedef complex<double> C;
struct Sys{ int N,D,G; double b,c; vector<C> W; // W[g*D+j]=exp(i n x_g)
  Sys(int N_,double b_,double c_):N(N_),D(2*N_+1),b(b_),c(c_){ G=6*N+2; W.resize(G*D); for(int g=0;g<G;g++)for(int j=0;j<D;j++) W[g*D+j]=polar(1.0,2*M_PI*g*(j-N)/G);}
  void nl(const C*u,C*out)const{ for(int j=0;j<D;j++) out[j]=0; for(int g=0;g<G;g++){ double re=0,im=0; const C*w=&W[g*D]; for(int j=0;j<D;j++){ re+=u[j].real()*w[j].real()-u[j].imag()*w[j].imag(); im+=u[j].real()*w[j].imag()+u[j].imag()*w[j].real(); }
      double y=re*re+im*im; double f=(b+c*y)*y; re*=f; im*=f; for(int j=0;j<D;j++) out[j]+=C(re*w[j].real()+im*w[j].imag(), im*w[j].real()-re*w[j].imag()); }
    for(int j=0;j<D;j++) out[j]/=G; }
  double H(const C*u)const{ double s=0; for(int j=0;j<D;j++) s+=(double)(j-N)*(j-N)*norm(u[j]); double p=0; for(int g=0;g<G;g++){ C z=0; for(int j=0;j<D;j++) z+=u[j]*W[g*D+j]; double y=norm(z); p+=b*y*y/2+c*y*y*y/3;} return s+p/G; }
};

// Resonance scan (item (b)): N>=3, k=2e_2+e_{-1}-2e_0-e_3 (|k|=6, sum k=0, sum nk=0, k.n^2=8+1-0-9=0), which changes E.
// I_2=a_2, I_{-1}=a_1, I_3=0.5 a_3, other modes 0.3 a_n, random phases; I_0=(1+delta) I_0^res with 2 I_0^res=2I_2+I_{-1}-I_3 (k.I=0).
// usage: resscan N b c theta lam0 T h phases ; output: delta, mean and max over phases of max_t |I_0(t)-I_0(0)|/a_1 and sup(E-E0)
int main(int argc,char**argv){
  int N=atoi(argv[1]); double b=atof(argv[2]),c=atof(argv[3]),theta=atof(argv[4]),lam0=atof(argv[5]),T=atof(argv[6]),h=atof(argv[7]); int P=atoi(argv[8]);
  Sys sy(N,b,c); int D=sy.D; vector<double>a(D); for(int j=0;j<D;j++){double n=abs(j-N); a[j]=exp(-2*lam0-(n>0?2*pow(n,theta):0.0));}
  vector<double> del; for(int i=2;i<argc-7;i++) del.push_back(atof(argv[i+7]));
  const double s15=sqrt(15.0); double cc[3]={0.5-s15/10,0.5,0.5+s15/10};
  double A[3][3]={{5./36,2./9-s15/15,5./36-s15/30},{5./36+s15/24,2./9,5./36-s15/24},{5./36+s15/30,2./9+s15/15,5./36}}; double B[3]={5./18,4./9,5./18};
  int S=P*(int)del.size(); vector<double> dI0(S),sE(S),dH(S),slow(S); mutex mu; int next=0;
  double I2=a[N+2],Im=a[N-1],I3=0.5*a[N+3],Ires=(2*I2+Im-I3)/2;
  auto work=[&](){ while(true){ int s; {lock_guard<mutex>l(mu); if(next>=S) return; s=next++;} int di=s/P,ph0=s%P;
     mt19937_64 g(77+ph0); uniform_real_distribution<double> ud(0,2*M_PI); vector<C>u(D),k[3],st(D),r(D); for(int i=0;i<3;i++) k[i].assign(D,0);
     for(int j=0;j<D;j++){ double I=0.3*a[j]; if(j==N+2) I=I2; if(j==N-1) I=Im; if(j==N+3) I=I3; if(j==N) I=Ires*(1+del[di]); u[j]=polar(sqrt(I),ud(g)); }
     vector<double>I0(D); double E0=0; for(int j=0;j<D;j++){I0[j]=norm(u[j]);E0+=I0[j]/a[j];} double H0=sy.H(u.data());
     vector<C> ph[3],phf(D); for(int i=0;i<3;i++){ph[i].resize(D); for(int j=0;j<D;j++) ph[i][j]=polar(1.0,-(double)(j-N)*(j-N)*cc[i]*h);} for(int j=0;j<D;j++) phf[j]=polar(1.0,-(double)(j-N)*(j-N)*h);
     double se=0,rm=0; long steps=lround(T/h);
     for(long q=0;q<steps;q++){
        for(int it=0;it<40;it++){ double err=0; vector<C> kn[3]; for(int i=0;i<3;i++){ kn[i].resize(D); for(int j=0;j<D;j++) st[j]=ph[i][j]*(u[j]+h*(A[i][0]*k[0][j]+A[i][1]*k[1][j]+A[i][2]*k[2][j])); sy.nl(st.data(),r.data()); for(int j=0;j<D;j++) kn[i][j]=C(0,-1)*conj(ph[i][j])*r[j]; }
          for(int i=0;i<3;i++) for(int j=0;j<D;j++){ err=max(err,abs(kn[i][j]-k[i][j])); k[i][j]=kn[i][j]; } if(err*h<1e-16) break; }
        for(int j=0;j<D;j++) u[j]=phf[j]*(u[j]+h*(B[0]*k[0][j]+B[1]*k[1][j]+B[2]*k[2][j]));
        for(int i=0;i<3;i++) for(int j=0;j<D;j++) k[i][j]*=phf[j];
        double E=0; for(int j=0;j<D;j++) E+=norm(u[j])/a[j]; se=max(se,fabs(E-E0)); rm=max(rm,fabs(norm(u[N])-I0[N])/a[N+1]); }
     dI0[s]=rm; sE[s]=se; dH[s]=fabs(sy.H(u.data())-H0)/fabs(H0); } };
  vector<thread> th; for(int i=0;i<8;i++) th.emplace_back(work); for(auto&t:th) t.join();
  double mh=0; for(double x:dH) mh=max(mh,x);
  printf("# N=%d b=%g c=%g theta=%g lam0=%g (a_1=%.3g, I_0^res/a_0=%.3f) T=%g phases=%d max rel.err H %.1e\n",N,b,c,theta,lam0,a[N+1],Ires/a[N],T,P,mh);
  for(size_t d=0;d<del.size();d++){ double m=0,M=0,e=0,Em=0; for(int p=0;p<P;p++){ m+=dI0[d*P+p]/P; M=max(M,dI0[d*P+p]); e+=sE[d*P+p]/P; Em=max(Em,sE[d*P+p]); } printf("  delta=%+.3f  max|dI_0|/a_1 mean %.4f max %.4f   sup|E-E0| mean %.4f max %.4f\n",del[d],m,M,e,Em); }
}
