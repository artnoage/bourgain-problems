// Galerkin system  i u_n' = n^2 u_n + ((|u|^2 + f2 |u|^4) u)_n , |n| <= N   (b = 1)
// Classical RK4 in the interaction picture; the nonlinearity is evaluated without aliasing.
// usage: nls N A M f2 T dt seed I0scale(-1 = random)  -> prints relative oscillation of the actions and the frequencies
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex C;
#define NMAX 12
static int N, P; static double f2;
static C E[2*NMAX+1][8*NMAX];
static void nl(const C *u, C *g){            // g_n = ((|u|^2+f2|u|^4)u)_n
  static C w[8*NMAX];
  for(int p=0;p<P;p++){ C z=0; for(int j=0;j<=2*N;j++) z+=u[j]*E[j][p]; double r=creal(z)*creal(z)+cimag(z)*cimag(z); w[p]=z*(r+f2*r*r); }
  for(int j=0;j<=2*N;j++){ C z=0; for(int p=0;p<P;p++) z+=w[p]*conj(E[j][p]); g[j]=z/P; }
}
static double drand(void){ return (rand()+0.5)/(RAND_MAX+1.0); }
int main(int c,char**v){
  N=atoi(v[1]); double A=atof(v[2]),M=atof(v[3]); f2=atof(v[4]); double T=atof(v[5]),dt=atof(v[6]); srand(atoi(v[7])); double tune=atof(v[8]);
  P=6*N+2; for(int j=0;j<=2*N;j++)for(int p=0;p<P;p++) E[j][p]=cexp(I*2*M_PI*(j-N)*p/P);
  int L=2*N+1; C a[L]; double I0[L],a0[L],lo[L],hi[L],mean[L];
  for(int j=0;j<L;j++){ int n=j-N; double w=abs(n)>1?abs(n):1; a0[j]=A*pow(w,-M); I0[j]=a0[j]*(0.5+0.5*drand()); double th=2*M_PI*drand(); a[j]=cexp(-I*th); }
  if(tune>=0){ // choose I_{-1} = 0.98 A and I_0 such that 2 I_2 + I_{-1} - 2 I_0 - I_3 = tune*A
    I0[N-1]=0.98*A; I0[N]=(2*I0[N+2]+I0[N-1]-I0[N+3]-tune*A)/2; }
  for(int j=0;j<L;j++){ a[j]*=sqrt(I0[j]); lo[j]=hi[j]=I0[j]; mean[j]=0; }
  double m0=0; for(int j=0;j<L;j++) m0+=I0[j];
  C ph[L],hf[L]; for(int j=0;j<L;j++){ int n=j-N; hf[j]=cexp(-I*(double)(n*n)*dt/2); }
  long S=(long)(T/dt); double phase[L]; C old[L]; memcpy(old,a,sizeof old); memset(phase,0,sizeof phase);
  C k1[L],k2[L],k3[L],k4[L],u[L];
  for(long s=1;s<=S;s++){                    // integrating-factor RK4
    nl(a,k1); for(int j=0;j<L;j++) u[j]=hf[j]*(a[j]-I*dt/2*k1[j]);
    nl(u,k2); for(int j=0;j<L;j++) u[j]=hf[j]*a[j]-I*dt/2*k2[j];
    nl(u,k3); for(int j=0;j<L;j++) u[j]=hf[j]*hf[j]*a[j]-I*dt*hf[j]*k3[j];
    nl(u,k4);
    for(int j=0;j<L;j++) a[j]=hf[j]*hf[j]*a[j]-I*dt/6*(hf[j]*hf[j]*k1[j]+2*hf[j]*(k2[j]+k3[j])+k4[j]);
    for(int j=0;j<L;j++){ double q=creal(a[j])*creal(a[j])+cimag(a[j])*cimag(a[j]); if(q<lo[j])lo[j]=q; if(q>hi[j])hi[j]=q; mean[j]+=q;
      int n=j-N; C r=a[j]*conj(old[j])*cexp(I*(double)(n*n)*dt); phase[j]-=carg(r); old[j]=a[j]; }
  }
  double m1=0; for(int j=0;j<L;j++) m1+=creal(a[j]*conj(a[j]));
  printf("N=%d A=%g M=%g f2=%g T=%g  mass error %.2e   5A^{1/2}=%.3f\n",N,A,M,f2,T,m1/m0-1,5*sqrt(A));
  double worst=0;
  for(int j=0;j<L;j++){ double r1=hi[j]/I0[j]-1,r2=1-lo[j]/I0[j]; double r=r1>r2?r1:r2; if(r>worst)worst=r;
    double om=phase[j]/T, I1=mean[j]/S; printf("  n=%3d I0/a=%.3f  rel.osc=%.4f   omega-n^2=%.6e   2m-I=%.6e  diff/A^2=%.3f\n",j-N,I0[j]/a0[j],r,om,2*m0-I1,(om-(2*m0-I1))/(A*A)); }
  double kI=2*I0[N+2]+I0[N-1]-2*I0[N]-I0[N+3];
  printf("  worst relative oscillation %.4f = %.3f A^{1/2};  k.I/A = %.4f\n",worst,worst/sqrt(A),kI/A);
  return 0;
}
