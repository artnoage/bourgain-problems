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
int main(int argc,char**argv){
  int N=atoi(argv[1]); double b=atof(argv[2]),c=atof(argv[3]),theta=atof(argv[4]),lam0=atof(argv[5]),T=atof(argv[6]),h=atof(argv[7]); int S=atoi(argv[8]); int mode=argc>9?atoi(argv[9]):0;
  Sys sy(N,b,c); int D=sy.D; vector<double>a(D); for(int j=0;j<D;j++){double n=abs(j-N); a[j]=exp(-2*lam0-(n>0?2*pow(n,theta):0.0));}
  const double s15=sqrt(15.0); double cc[3]={0.5-s15/10,0.5,0.5+s15/10};
  double A[3][3]={{5./36,2./9-s15/15,5./36-s15/30},{5./36+s15/24,2./9,5./36-s15/24},{5./36+s15/30,2./9+s15/15,5./36}}; double B[3]={5./18,4./9,5./18};
  vector<double> supE(S),relm(S),dH(S),dM(S),E00(S),supE10(S); mutex mu; int next=0; auto work=[&](){ while(true){ int s; {lock_guard<mutex>l(mu); if(next>=S) return; s=next++;}
     mt19937_64 g(1000+s); normal_distribution<double> nd(0,sqrt(0.5)); vector<C>u(D),k[3],st(D),r(D); for(int i=0;i<3;i++) k[i].assign(D,0);
     for(int j=0;j<D;j++) u[j]=sqrt(a[j])*C(nd(g),nd(g));
     if(mode==1){ // resonant datum for the quintic term: k=2e_{-1}+e_2-2e_1-e_{-2}, all actions such that k.I=0 
        for(int j=0;j<D;j++) u[j]=sqrt(a[N+ (N>=1?1:0)])*1e-3*C(nd(g),nd(g)); double A1=sqrt(a[N+1]),A2=sqrt(a[N+1]); u[N-1]=A1*1.0; u[N+2]=A2*polar(1.0,1.0); u[N+1]=A1*0.6*polar(1.0,0.3); u[N-2]=A2*0.6*polar(1.0,2.0);
     }
     vector<double>I0(D); double E0=0,M0=0; for(int j=0;j<D;j++){I0[j]=norm(u[j]);E0+=I0[j]/a[j];M0+=I0[j];} double H0=sy.H(u.data());
     vector<C> ph[3],phf(D); for(int i=0;i<3;i++){ph[i].resize(D); for(int j=0;j<D;j++) ph[i][j]=polar(1.0,-(double)(j-N)*(j-N)*cc[i]*h);} for(int j=0;j<D;j++) phf[j]=polar(1.0,-(double)(j-N)*(j-N)*h);
     double se=0,rm=0; long steps=lround(T/h); double se10=0;
     for(long q=0;q<steps;q++){ // v(t)=e^{i n^2 (t-t0)}u ; v' = -i e^{i n^2 s} NL(e^{-i n^2 s} v)
        for(int it=0;it<40;it++){ double err=0; vector<C> kn[3]; for(int i=0;i<3;i++){ kn[i].resize(D); for(int j=0;j<D;j++) st[j]=ph[i][j]*(u[j]+h*(A[i][0]*k[0][j]+A[i][1]*k[1][j]+A[i][2]*k[2][j])); sy.nl(st.data(),r.data()); for(int j=0;j<D;j++) kn[i][j]=C(0,-1)*conj(ph[i][j])*r[j]; }
          for(int i=0;i<3;i++) for(int j=0;j<D;j++){ err=max(err,abs(kn[i][j]-k[i][j])); k[i][j]=kn[i][j]; } if(err*h<1e-16) break; }
        for(int j=0;j<D;j++) u[j]=phf[j]*(u[j]+h*(B[0]*k[0][j]+B[1]*k[1][j]+B[2]*k[2][j]));
        // rotate k as initial guess for the next step
        for(int i=0;i<3;i++) for(int j=0;j<D;j++) k[i][j]*=phf[j];
        double E=0; for(int j=0;j<D;j++){ double I=norm(u[j]); E+=I/a[j]; rm=max(rm,fabs(I-I0[j])/a[j]); } se=max(se,E-E0); if(q<steps/10) se10=se; }
     double M1=0; for(int j=0;j<D;j++) M1+=norm(u[j]); supE[s]=se; supE10[s]=se10; relm[s]=rm; dH[s]=fabs(sy.H(u.data())-H0)/fabs(H0); dM[s]=fabs(M1-M0)/M0; E00[s]=E0; } };
  vector<thread> th; for(int i=0;i<8;i++) th.emplace_back(work); for(auto&t:th) t.join();
  vector<double> x=supE; sort(x.begin(),x.end()); vector<double> y=relm; sort(y.begin(),y.end()); int le1=0; for(double v:x) if(v<=1) le1++; double md=0,mm=0; for(int s=0;s<S;s++){md=max(md,dH[s]);mm=max(mm,dM[s]);} vector<double> x10=supE10; sort(x10.begin(),x10.end()); int le10=0,cross=0,zero10=0; vector<double> rat; for(int s=0;s<S;s++){ if(supE10[s]<=1) le10++; if(supE10[s]<=1&&supE[s]>1) cross++; if(supE10[s]<=1e-12) zero10++; else rat.push_back(supE[s]/supE10[s]); } sort(rat.begin(),rat.end()); 
  printf("N=%d b=%g c=%g theta=%g lam0=%g T=%g h=%g samples=%d: P(sup(E-E0)<=1)=%.3f, sup(E-E0) median %.4g, 90%% %.4g, max %.4g; max_n|dI_n|/a_n median %.4g max %.4g; P at T/10 %.3f, crossed 1 between T/10 and T: %d, median sup_{T/10} %.4g, ratio sup_T/sup_{T/10} median %.3f max %.3f (over %d samples with sup_{T/10}>1e-12, %d excluded); rel.err H %.1e M %.1e\n",N,b,c,theta,lam0,T,h,S,(double)le1/S,x[S/2],x[(int)(0.9*S)],x[S-1],y[S/2],y[S-1],(double)le10/S,cross,x10[S/2],rat.empty()?0.0:rat[rat.size()/2],rat.empty()?0.0:rat.back(),(int)rat.size(),zero10,md,mm);
}
