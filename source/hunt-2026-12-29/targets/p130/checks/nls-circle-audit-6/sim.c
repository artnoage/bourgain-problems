// Galerkin truncation |n|<=K of  i u_t = -u_xx + (b|u|^2 + c|u|^4) u ; RK4 in the interaction picture. Numerical illustration only.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#define K 4
#define NM (2*K+1)
#define G 32
typedef double complex C;
static C E[G][NM]; static double b=1.0,c=1.0;
static void rhs(const C*restrict u,C*restrict r){           // -i * (f(|u|^2)u)_n
  double gr[G],gi[G];
  for(int g=0;g<G;g++){ double x=0,y=0; for(int k=0;k<NM;k++){ double er=creal(E[g][k]),ei=cimag(E[g][k]),ur=creal(u[k]),ui=cimag(u[k]); x+=er*ur-ei*ui; y+=er*ui+ei*ur;}
    double s=x*x+y*y, f=b*s+c*s*s; gr[g]=f*x; gi[g]=f*y; }
  for(int k=0;k<NM;k++){ double x=0,y=0; for(int g=0;g<G;g++){ double er=creal(E[g][k]),ei=-cimag(E[g][k]); x+=er*gr[g]-ei*gi[g]; y+=er*gi[g]+ei*gr[g]; } x/=G;y/=G; r[k]= y - I*x; }
}
static double energy(const C*u){ double H=0; for(int k=0;k<NM;k++){int n=k-K; H+=n*n*(creal(u[k])*creal(u[k])+cimag(u[k])*cimag(u[k]));}
  double P=0; for(int g=0;g<G;g++){C z=0; for(int k=0;k<NM;k++) z+=E[g][k]*u[k]; double s=creal(z*conj(z)); P+=b*s*s/2+c*s*s*s/3;} return H+P/G; }
static double rnd(void){return (rand()+0.5)/(RAND_MAX+1.0);}
int main(int ac,char**av){
  double A=atof(av[1]),M=atof(av[2]),T=atof(av[3]),dt=atof(av[4]); int seed=atoi(av[5]); b=atof(av[6]); c=atof(av[7]);
  for(int g=0;g<G;g++)for(int k=0;k<NM;k++)E[g][k]=cexp(I*2*M_PI*g*(k-K)/G);
  srand(seed*7919+13); C u[NM]; double v0[NM];
  for(int k=0;k<NM;k++){int n=abs(k-K); double a=A*pow(n<1?1:n,-M); double I0=a*(0.5+0.5*rnd()),ph=2*M_PI*rnd(); v0[k]=I0; u[k]=sqrt(I0)*cexp(-I*ph);}
  C h[NM],h2[NM]; for(int k=0;k<NM;k++){int n=k-K; h[k]=cexp(-I*(double)(n*n)*dt/2); h2[k]=h[k]*h[k];}
  double D[NM]={0},D10[NM]={0},E0=energy(u); long nst=(long)(T/dt);
  for(long st=0;st<nst;st++){
    C k1[NM],k2[NM],k3[NM],k4[NM],w[NM];
    rhs(u,k1); for(int k=0;k<NM;k++) w[k]=h[k]*(u[k]+0.5*dt*k1[k]);
    rhs(w,k2); for(int k=0;k<NM;k++) w[k]=h[k]*u[k]+0.5*dt*k2[k];
    rhs(w,k3); for(int k=0;k<NM;k++) w[k]=h2[k]*u[k]+dt*h[k]*k3[k];
    rhs(w,k4); for(int k=0;k<NM;k++) u[k]=h2[k]*u[k]+dt/6*(h2[k]*k1[k]+2*h[k]*(k2[k]+k3[k])+k4[k]);
    if(st%10==0) for(int k=0;k<NM;k++){ double r=fabs((creal(u[k])*creal(u[k])+cimag(u[k])*cimag(u[k]))/v0[k]-1); if(r>D[k])D[k]=r; }
    if(st==nst/10) for(int k=0;k<NM;k++) D10[k]=D[k];
  }
  double x=2*v0[K-1]-2*v0[K+1]+v0[K+2]-v0[K-2];       // divisor/(-b) of the six-wave resonance u_{-1}^2 u_2 / (u_1^2 u_{-2})
  double C6=6*c*v0[K-1]*v0[K+1]*sqrt(v0[K+2]*v0[K-2]); double width=10*sqrt(0.4*fabs(C6/b));
  printf("A=%g M=%g seed=%d x/A=%.4f width/A=%.4f dE=%.1e | D(T/10):",A,M,seed,x/A,width/A,fabs(energy(u)/E0-1));
  for(int k=0;k<NM;k++)printf(" %.3f",D10[k]); printf(" | D(T):"); for(int k=0;k<NM;k++)printf(" %.3f",D[k]); printf("\n"); return 0; }
