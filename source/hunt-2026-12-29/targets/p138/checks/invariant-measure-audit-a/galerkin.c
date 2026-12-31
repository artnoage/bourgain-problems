// Galerkin system  i u_t = -u_xx + Pi_N( (|u|^2 + c2 |u|^4) u ),  |n|<=N, torus R/2piZ.
// Integrating-factor RK4 with de-aliased FFT (grid > 6N). Nested Gaussian data u_n(0)=sqrt(A)<n>^(-M/2) zeta_n.
// Reports sup_t |E(u(t))-E(u(0))|,  sup_t sum_n | |u_n(t)|^2-|u_n(0)|^2 |/abar_n,  drift of mass and energy.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <fftw3.h>
#include <omp.h>
#include <stdint.h>
typedef double complex C;
static uint64_t s_[4];
#pragma omp threadprivate(s_)
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static double unif(uint64_t*x){return ((sm(x)>>11)+0.5)/9007199254740992.0;}
static int smooth(int n){for(;;n++){int m=n;while(m%2==0)m/=2;while(m%3==0)m/=3;while(m%5==0)m/=5;if(m==1)return n;}}
int main(int argc,char**argv){
  double A=atof(argv[1]); int M=atoi(argv[2]); double c2=atof(argv[3]); double T=atof(argv[4]); double cfl=atof(argv[5]);
  int seeds=atoi(argv[6]); int nN=argc-7; int NN[16]; for(int i=0;i<nN;i++)NN[i]=atoi(argv[7+i]);
  int tasks=seeds*nN;
  double *res=calloc(tasks*8,sizeof(double));
  #pragma omp parallel for schedule(dynamic,1)
  for(int task=tasks-1;task>=0;task--){
    int iN=task%nN, seed=task/nN; int N=NN[iN]; int G=smooth(6*N+1); int L=2*N+1;
    fftw_complex *in,*out; fftw_plan pb,pf;
    #pragma omp critical
    { in=fftw_malloc(G*sizeof(C)); out=fftw_malloc(G*sizeof(C)); pb=fftw_plan_dft_1d(G,in,out,FFTW_BACKWARD,FFTW_MEASURE); pf=fftw_plan_dft_1d(G,out,in,FFTW_FORWARD,FFTW_MEASURE); }
    C *u=malloc(L*sizeof(C)),*k1=malloc(L*sizeof(C)),*k2=malloc(L*sizeof(C)),*k3=malloc(L*sizeof(C)),*k4=malloc(L*sizeof(C)),*w=malloc(L*sizeof(C)),*Eh=malloc(L*sizeof(C)),*E1=malloc(L*sizeof(C));
    double *I0=malloc(L*sizeof(double)),*wt=malloc(L*sizeof(double));
    // nested data: zeta_n generated in the order 0,1,-1,2,-2,...
    uint64_t st=1000003ULL*(seed+1)+17;
    for(int j=0;j<L;j++){ int n=(j==0)?0:((j%2)?(j+1)/2:-(j/2)); double a=unif(&st),b=unif(&st); double R=sqrt(-log(a)); C z=R*cexp(I*2*M_PI*b); double br=fmax(1.0,abs(n)); u[n+N]=sqrt(A)*pow(br,-0.5*M)*z; wt[n+N]=pow(br,M)/A; }
    double h=cfl/((double)N*N); long steps=(long)ceil(T/h); h=T/steps;
    for(int i=0;i<L;i++){int n=i-N; Eh[i]=cexp(-I*(double)n*n*h/2); E1[i]=cexp(-I*(double)n*n*h);}
    #define F(x,k) do{ for(int g_=0;g_<G;g_++)in[g_]=0; for(int i=0;i<L;i++){int n=i-N; in[(n+G)%G]=(x)[i];} fftw_execute(pb); \
      for(int g_=0;g_<G;g_++){double y=creal(out[g_])*creal(out[g_])+cimag(out[g_])*cimag(out[g_]); out[g_]*=(y+c2*y*y);} fftw_execute(pf); \
      for(int i=0;i<L;i++){int n=i-N; (k)[i]=-I*in[(n+G)%G]/G;} }while(0)
    double E0=0,m0=0,H0=0; for(int i=0;i<L;i++){I0[i]=creal(u[i]*conj(u[i]));E0+=I0[i]*wt[i];m0+=I0[i];}
    #define HAM(H) do{ H=0; for(int g_=0;g_<G;g_++)in[g_]=0; for(int i=0;i<L;i++){int n=i-N; in[(n+G)%G]=u[i]; H+=(double)n*n*creal(u[i]*conj(u[i]));} fftw_execute(pb); double s=0; for(int g_=0;g_<G;g_++){double y=creal(out[g_])*creal(out[g_])+cimag(out[g_])*cimag(out[g_]); s+=y*y/2+c2*y*y*y/3;} H+=s/G; }while(0)
    HAM(H0);
    double supE=0,supS=0,supEhalf=0; int every=(int)fmax(1,floor(0.002/h));
    for(long t=1;t<=steps;t++){
      F(u,k1);
      for(int i=0;i<L;i++) w[i]=Eh[i]*(u[i]+0.5*h*k1[i]);
      F(w,k2);
      for(int i=0;i<L;i++) w[i]=Eh[i]*u[i]+0.5*h*k2[i];
      F(w,k3);
      for(int i=0;i<L;i++) w[i]=E1[i]*u[i]+h*Eh[i]*k3[i];
      F(w,k4);
      for(int i=0;i<L;i++) u[i]=E1[i]*u[i]+h/6*(E1[i]*k1[i]+2*Eh[i]*(k2[i]+k3[i])+k4[i]);
      if(t%every==0||t==steps){ double e=0,s=0; for(int i=0;i<L;i++){double Ii=creal(u[i]*conj(u[i])); double d=(Ii-I0[i])*wt[i]; e+=d; s+=fabs(d);} if(fabs(e)>supE)supE=fabs(e); if(s>supS)supS=s; if(t<=steps/2&&supE>supEhalf)supEhalf=supE; }
    }
    double H1,m1=0; HAM(H1); for(int i=0;i<L;i++)m1+=creal(u[i]*conj(u[i]));
    double*r=res+8*task; r[0]=supE;r[1]=supS;r[2]=supEhalf;r[3]=fabs(m1-m0)/m0;r[4]=fabs(H1-H0)/fabs(H0);r[5]=E0;
    #pragma omp critical
    { fprintf(stderr,"seed %d N %d done supE %.5f supS %.5f\n",seed,N,supE,supS); }
  }
  printf("A=%g M=%d c2=%g T=%g cfl=%g  (4 sqrt(A)=%.4f)\n",A,M,c2,T,cfl,4*sqrt(A));
  printf("%5s %5s %12s %12s %12s %12s %10s %10s\n","seed","N","E(u0)","sup|dE|","sup|dE|,T/2","sup sum|dI|/a","dmass","denergy");
  for(int s=0;s<seeds;s++)for(int i=0;i<nN;i++){double*r=res+8*(s*nN+i);printf("%5d %5d %12.4f %12.6f %12.6f %12.6f %10.1e %10.1e\n",s,NN[i],r[5],r[0],r[2],r[1],r[3],r[4]);}
  printf("mean over seeds:\n");
  for(int i=0;i<nN;i++){double a=0,b=0,mx=0;for(int s=0;s<seeds;s++){double*r=res+8*(s*nN+i);a+=r[0];b+=r[1];if(r[0]>mx)mx=r[0];}printf("N=%5d  mean sup|dE| %.6f  max %.6f   mean sup sum|dI|/a %.6f\n",NN[i],a/seeds,mx,b/seeds);}
}
