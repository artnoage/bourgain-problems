// Slow motion of the actions (evidence only).  Galerkin system i u_t = -u_xx + Pi_N((|u|^2 + c2|u|^4)u).
// For every mode the mean of |u_n|^2 over windows of length W is computed; delta_n = (max - min over the windows)/abar_n.
// The fast oscillations (first transformation, relative size A/<n>) are averaged out; delta_n measures the slow part (the iteration).
// Printed: mean over the seeds of delta_n + delta_{-n}, and of the sum over all n; also the range of the window means of E.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <fftw3.h>
#include <omp.h>
#include <stdint.h>
typedef double complex C;
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static double unif(uint64_t*x){return ((sm(x)>>11)+0.5)/9007199254740992.0;}
static int smooth(int n){for(;;n++){int m=n;while(m%2==0)m/=2;while(m%3==0)m/=3;while(m%5==0)m/=5;if(m==1)return n;}}
int main(int argc,char**argv){
  double A=atof(argv[1]); int M=atoi(argv[2]); double c2=atof(argv[3]); double T=atof(argv[4]); double cfl=atof(argv[5]); double W=atof(argv[6]);
  int seeds=atoi(argv[7]); int nN=argc-8; int NN[16]; for(int i=0;i<nN;i++)NN[i]=atoi(argv[8+i]);
  int tasks=seeds*nN; double *res=calloc(tasks*600,sizeof(double));
  #pragma omp parallel for schedule(dynamic,1)
  for(int task=tasks-1;task>=0;task--){
    int iN=task%nN, seed=task/nN; int N=NN[iN]; int G=smooth(6*N+1); int L=2*N+1;
    fftw_complex *in,*out; fftw_plan pb,pf;
    #pragma omp critical
    { in=fftw_malloc(G*sizeof(C)); out=fftw_malloc(G*sizeof(C)); pb=fftw_plan_dft_1d(G,in,out,FFTW_BACKWARD,FFTW_MEASURE); pf=fftw_plan_dft_1d(G,out,in,FFTW_FORWARD,FFTW_MEASURE); }
    C *u=malloc(L*sizeof(C)),*k1=malloc(L*sizeof(C)),*k2=malloc(L*sizeof(C)),*k3=malloc(L*sizeof(C)),*k4=malloc(L*sizeof(C)),*w=malloc(L*sizeof(C)),*Eh=malloc(L*sizeof(C)),*E1=malloc(L*sizeof(C));
    double *I0=malloc(L*sizeof(double)),*wt=malloc(L*sizeof(double));
    uint64_t st=1000003ULL*(seed+1)+17;
    for(int j=0;j<L;j++){ int n=(j==0)?0:((j%2)?(j+1)/2:-(j/2)); double a=unif(&st),b=unif(&st); double R=sqrt(-log(a)); C z=R*cexp(I*2*M_PI*b); double br=fmax(1.0,abs(n)); u[n+N]=sqrt(A)*pow(br,-0.5*M)*z; wt[n+N]=pow(br,M)/A; }
    double h=cfl/((double)N*N); long steps=(long)ceil(T/h); h=T/steps;
    for(int i=0;i<L;i++){int n=i-N; Eh[i]=cexp(-I*(double)n*n*h/2); E1[i]=cexp(-I*(double)n*n*h);}
    #define F(x,k) do{ for(int g_=0;g_<G;g_++)in[g_]=0; for(int i=0;i<L;i++){int n=i-N; in[(n+G)%G]=(x)[i];} fftw_execute(pb); \
      for(int g_=0;g_<G;g_++){double y=creal(out[g_])*creal(out[g_])+cimag(out[g_])*cimag(out[g_]); out[g_]*=(y+c2*y*y);} fftw_execute(pf); \
      for(int i=0;i<L;i++){int n=i-N; (k)[i]=-I*in[(n+G)%G]/G;} }while(0)
    for(int i=0;i<L;i++)I0[i]=creal(u[i]*conj(u[i]));
    double *acc=calloc(L,sizeof(double)),*mx=malloc(L*sizeof(double)),*mn=malloc(L*sizeof(double)); for(int i=0;i<L;i++){mx[i]=-1e300;mn[i]=1e300;} double Emx=-1e300,Emn=1e300;
    long per=(long)round(W/h),cnt=0;
    for(long t=1;t<=steps;t++){
      F(u,k1); for(int i=0;i<L;i++) w[i]=Eh[i]*(u[i]+0.5*h*k1[i]);
      F(w,k2); for(int i=0;i<L;i++) w[i]=Eh[i]*u[i]+0.5*h*k2[i];
      F(w,k3); for(int i=0;i<L;i++) w[i]=E1[i]*u[i]+h*Eh[i]*k3[i];
      F(w,k4); for(int i=0;i<L;i++) u[i]=E1[i]*u[i]+h/6*(E1[i]*k1[i]+2*Eh[i]*(k2[i]+k3[i])+k4[i]);
      for(int i=0;i<L;i++)acc[i]+=creal(u[i]*conj(u[i])); cnt++;
      if(cnt==per){ double e=0; for(int i=0;i<L;i++){double v=acc[i]/cnt*wt[i]; e+=v; if(v>mx[i])mx[i]=v; if(v<mn[i])mn[i]=v; acc[i]=0;} if(e>Emx)Emx=e; if(e<Emn)Emn=e; cnt=0; }
    }
    double*r=res+600*task; double tot=0; for(int n=0;n<=N;n++){double d=mx[n+N]-mn[n+N]; if(n)d+=mx[N-n]-mn[N-n]; r[n]=d; tot+=d;} r[598]=tot; r[599]=Emx-Emn;
  }
  printf("A=%g M=%d c2=%g T=%g window=%g seeds=%d\n",A,M,c2,T,W,seeds);
  for(int i=0;i<nN;i++){int N=NN[i];printf("N=%d: sum over n of delta_n: %.5f   range of the window means of E: %.5f\n   |n|: delta_n+delta_-n :",N,({double a=0;for(int s=0;s<seeds;s++)a+=res[600*(s*nN+i)+598];a/seeds;}),({double a=0;for(int s=0;s<seeds;s++)a+=res[600*(s*nN+i)+599];a/seeds;}));
    for(int n=0;n<=N;n++){double a=0;for(int s=0;s<seeds;s++)a+=res[600*(s*nN+i)+n];printf(" %d:%.2e",n,a/seeds);}printf("\n");}
}
