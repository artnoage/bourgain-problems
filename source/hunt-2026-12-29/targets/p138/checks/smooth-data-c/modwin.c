// Galerkin system of i u_t = -u_xx + f(|u|^2)u, f(y) = y + c2*y^2, modes |n|<=N, exact convolutions, IF-RK4.
// Prints  N, sample, sup_t |E(u(t))-E(u(0))|/A,  sup_t sum_n | |u_n(t)|^2-|u_n(0)|^2 | / bar a_n / A ,
//         sup_t max_n rel. change of |u_n|^2 / A, mass and energy drift.
// E(u) = sum |u_n|^2/bar a_n, bar a_n = A exp(-L(log<n>)), L(t) = M t + kap*((1+t)^{1+al}-1)/(1+al).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex C;
#define MAXN 70
static int N; static double c2;
static C w[8*MAXN+1], w2[8*MAXN+1];
// u[n+N], |n|<=N ; w = |u|^2, modes |k|<=2N ; w2 = w*w restricted to |k|<=2N
static void nonlin(const C*u, C*F){
  int K=2*N;
  for(int k=0;k<=K;k++){ C s=0; // w_k = sum_n u_{n+k} conj(u_n)
    int lo=-N, hi=N-k; for(int n=lo;n<=hi;n++) s+=u[n+k+N]*conj(u[n+N]);
    w[K+k]=s; w[K-k]=conj(s); }
  if(c2!=0){ for(int k=0;k<=K;k++){ C s=0; for(int a=k-K;a<=K;a++) s+=w[K+a]*w[K+k-a]; w2[K+k]=s; w2[K-k]=conj(s);} 
    for(int k=0;k<=2*K;k++) w[k]+=c2*w2[k]; }
  for(int n=-N;n<=N;n++){ C s=0; for(int m=-N;m<=N;m++) s+=w[K+n-m]*u[m+N]; F[n+N]=s; }
}
static double gauss(void){ double a=(rand()+1.0)/(RAND_MAX+2.0), b=(rand()+1.0)/(RAND_MAX+2.0); return sqrt(-log(a))*cos(2*M_PI*b); }
static double E4(const C*u,const double*ia){ // ia = 1/bar a_n ; E4 = 1/2 Re sum_{a+b=c+d, D!=0} Psi/D u_a u_b conj(u_c u_d)
  double s=0;
  for(int a=-N;a<=N;a++) for(int b=a;b<=N;b++){ C ab=u[a+N]*u[b+N]; double m1=(a==b)?1:2; double pa=ia[a+N]+ia[b+N];
    for(int c=-N;c<=N;c++){ int d=a+b-c; if(d<-N||d>N||d<c) continue; long D=(long)a*a+(long)b*b-(long)c*c-(long)d*d; if(D==0) continue;
      double m2=(c==d)?1:2; double psi=pa-ia[c+N]-ia[d+N]; s+=m1*m2*psi/(double)D*creal(ab*conj(u[c+N]*u[d+N])); } }
  return 0.5*s; }
int main(int argc,char**argv){
  N=atoi(argv[1]); double A=atof(argv[2]), M=atof(argv[3]), kap=atof(argv[4]), al=atof(argv[5]); c2=atof(argv[6]);
  double T=atof(argv[7]), h=atof(argv[8]); int ns=atoi(argv[9]); int NMAX=atoi(argv[10]); int every=atoi(argv[11]);
  double abar[2*MAXN+1];
  for(int n=-NMAX;n<=NMAX;n++){ double t=log(fmax(1,abs(n))); abar[n+NMAX]=A*exp(-(M*t+kap*(pow(1+t,1+al)-1)/(1+al))); }
  int D=2*N+1; C u[2*MAXN+1],v[2*MAXN+1],k1[2*MAXN+1],k2[2*MAXN+1],k3[2*MAXN+1],k4[2*MAXN+1],e1[2*MAXN+1],e2[2*MAXN+1];
  for(int n=-N;n<=N;n++){ e1[n+N]=cexp(-I*(double)(n*n)*h/2); e2[n+N]=e1[n+N]*e1[n+N]; }
  for(int smp=(argc>12?atoi(argv[12]):0);smp<ns;smp++){
    srand(1000+smp);
    // the same Gaussian variables for all N (drawn up to NMAX)
    C g[2*MAXN+1]; for(int j=0;j<=NMAX;j++) for(int sg=0;sg<2;sg++){ double x=gauss(),y=gauss(); int n=sg?-j:j; g[n+NMAX]=x+I*y; }
    double p0[2*MAXN+1];
    for(int n=-N;n<=N;n++){ u[n+N]=sqrt(abar[n+NMAX])*g[n+NMAX]; p0[n+N]=creal(u[n+N]*conj(u[n+N])); }
    double ia[2*MAXN+1]; for(int i=0;i<D;i++) ia[i]=1/abar[i-N+NMAX]; double q0=E4(u,ia), sM=0, s4=0; double sE=0,sR=0,sr=0,m0=0,mT=0; double av[2*MAXN+1]; long cnt=0; for(int i=0;i<D;i++) av[i]=0; double qa=0; for(int i=0;i<D;i++) m0+=p0[i];
    long st=(long)(T/h);
    long nextp=st/64; for(long s=0;s<st;s++){ if(s==nextp){ printf("   N %d smp %d t=%g supE/A %.3f supE4/A %.3f supM/A %.4f\n",N,smp,s*h,sE/A,s4/A,sM/A); fflush(stdout); nextp*=2; }
      nonlin(u,k1); for(int i=0;i<D;i++) v[i]=e1[i]*(u[i]-I*h/2*k1[i]);
      nonlin(v,k2); for(int i=0;i<D;i++) v[i]=e1[i]*u[i]-I*h/2*k2[i];
      nonlin(v,k3); for(int i=0;i<D;i++) v[i]=e2[i]*u[i]-I*h*e1[i]*k3[i];
      nonlin(v,k4); for(int i=0;i<D;i++) u[i]=e2[i]*u[i]-I*h/6*(e2[i]*k1[i]+2*e1[i]*(k2[i]+k3[i])+k4[i]);
      double dE=0,dR=0,dr=0; for(int i=0;i<D;i++){ double p=creal(u[i]*conj(u[i])); double x=(p-p0[i])/abar[i-N+NMAX]; dE+=x; dR+=fabs(x); double y=fabs(p-p0[i])/p0[i]; if(y>dr) dr=y; }
      if(s%every==0){ double q=E4(u,ia); for(int i=0;i<D;i++) av[i]+=creal(u[i]*conj(u[i])); cnt++; qa+=dE+q-q0; if(cnt==(st/every)/64){ printf("W t=%g D(E+E4)/A=%.3f dI/abar/A:",(s*h),qa/cnt/A); for(int i=0;i<D;i++) printf(" %.3f",(av[i]/cnt-p0[i])/abar[i-N+NMAX]/A); printf("\n"); printf("I/A:"); for(int i=0;i<D;i++) printf(" %.7g",av[i]/cnt/A); printf("\n"); fflush(stdout); for(int i=0;i<D;i++) av[i]=0; cnt=0; qa=0; } if(fabs(q)>s4) s4=fabs(q); if(fabs(dE+q-q0)>sM) sM=fabs(dE+q-q0); if(fabs(dE)>sE) sE=fabs(dE); } if(dR>sR) sR=dR; if(dr>sr) sr=dr;
    }
    for(int i=0;i<D;i++) mT+=creal(u[i]*conj(u[i]));
    printf("%d %d supE/A %.4f sup|E4|/A %.4f sup|D(E+E4)|/A^2 %.4f  ratio %.2e mass %.1e\n",N,smp,sE/A,s4/A,sM/A/A,sM/sE,fabs(mT-m0)/m0); fflush(stdout);
  }
}
