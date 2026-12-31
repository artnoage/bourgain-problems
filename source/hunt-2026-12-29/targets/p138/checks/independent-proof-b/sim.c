// truncated NLS i u_t = -u_xx + Pi_N( (y+y^2)(|u|^2) u ), |n|<=N ; interaction picture RK4; sup_t (E(t)-E(0)) for typical data
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static double gauss(unsigned int*s){double a=(rand_r(s)+1.0)/(RAND_MAX+2.0),b=(rand_r(s)+1.0)/(RAND_MAX+2.0);return sqrt(-2*log(a))*cos(2*M_PI*b);}
int main(int c,char**v){
  int N=atoi(v[1]); double lam0=atof(v[2]),theta=atof(v[3]),T=atof(v[4]),h=atof(v[5]); int S=atoi(v[6]); double c2=atof(v[7]);
  int L=2*N+1,M=6*N+2; cd*W=malloc(sizeof(cd)*M*L);
  for(int j=0;j<M;j++)for(int n=-N;n<=N;n++)W[j*L+n+N]=cexp(I*2*M_PI*n*(double)j/M);
  double*a=malloc(sizeof(double)*L); for(int n=-N;n<=N;n++)a[n+N]=exp(-2*lam0-2*(n?pow(abs(n),theta):0));
  double*res=malloc(sizeof(double)*S),*dr=malloc(sizeof(double)*S);
  #pragma omp parallel for schedule(dynamic)
  for(int s=0;s<S;s++){
    unsigned int seed=1000+s; cd w[L],k1[L],k2[L],k3[L],k4[L],t[L],g[M];
    double E0=0,M0=0; for(int j=0;j<L;j++){double x=gauss(&seed),y=gauss(&seed); w[j]=sqrt(a[j]/2)*(x+I*y);E0+=creal(w[j]*conj(w[j]))/a[j];M0+=creal(w[j]*conj(w[j]));}
    double sup=0; long st=(long)(T/h); cd ph[L],hf[L],fu[L]; for(int j=0;j<L;j++){hf[j]=cexp(-I*(double)((j-N)*(j-N))*h/2);fu[j]=hf[j]*hf[j];}
    // Lawson RK4
    #define RHS(in,out) {for(int q=0;q<M;q++){cd z=0;for(int j=0;j<L;j++)z+=W[q*L+j]*in[j];double y=creal(z*conj(z));g[q]=(y+c2*y*y)*z;} \
       for(int j=0;j<L;j++){cd z=0;for(int q=0;q<M;q++)z+=conj(W[q*L+j])*g[q];out[j]=-I*z/(double)M;}}
    for(long r=0;r<st;r++){
      RHS(w,k1); for(int j=0;j<L;j++)t[j]=hf[j]*(w[j]+h/2*k1[j]);
      RHS(t,k2); for(int j=0;j<L;j++)t[j]=hf[j]*w[j]+h/2*k2[j];
      RHS(t,k3); for(int j=0;j<L;j++)t[j]=fu[j]*w[j]+h*hf[j]*k3[j];
      RHS(t,k4); for(int j=0;j<L;j++)w[j]=fu[j]*w[j]+h/6*(fu[j]*k1[j]+2*hf[j]*(k2[j]+k3[j])+k4[j]);
      double E=0;for(int j=0;j<L;j++)E+=creal(w[j]*conj(w[j]))/a[j]; if(E-E0>sup)sup=E-E0;
    }
    double M1=0;for(int j=0;j<L;j++)M1+=creal(w[j]*conj(w[j])); res[s]=sup;dr[s]=fabs(M1-M0)/M0;
  }
  double mx=0,md=0,av=0;int bad=0;for(int s=0;s<S;s++){av+=res[s]/S;if(res[s]>mx)mx=res[s];if(res[s]>1)bad++;if(dr[s]>md)md=dr[s];}
  printf("N=%d lam0=%.2f theta=%.3f T=%.0f samples=%d: mean sup(E(t)-E(0))=%.4f max=%.4f fraction>1: %.3f  (rel. mass drift %.1e)\n",N,lam0,theta,T,S,av,mx,(double)bad/S,md);
}
