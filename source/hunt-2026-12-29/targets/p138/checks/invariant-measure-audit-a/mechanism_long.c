// Long-time version of mechanism.c: suprema over [0,T/1000], [0,T/100], [0,T/10], [0,T/2], [0,T] (evidence only).
// Galerkin system i u_t = -u_xx + Pi_N((|u|^2 + c2|u|^4)u).  Along the solution we compare
//   dE(t)  = E(u(t)) - E(u(0))                                     and
//   dE2(t) = [E - S1](u(t)) - [E - S1](u(0)),   S1 = {E,F_(1)} = -(1/2) sum_{a+b=c+d, {a,b}!={c,d}} (Psi/D) u_a u_b conj(u_c u_d),
//   D = c^2+d^2-a^2-b^2,  Psi = (<c>^M+<d>^M-<a>^M-<b>^M)/A.
// If the change of E comes from the first transformation, sup|dE2| is smaller than sup|dE| by a factor of the order A.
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
static double S1(const C*u,int N,int M,double A){ // O(N^3)
  int L=2*N+1; double *w=malloc(L*sizeof(double)); for(int i=0;i<L;i++)w[i]=pow(fmax(1.0,abs(i-N)),M)/A;
  double s=0;
  for(int a=-N;a<=N;a++)for(int b=a;b<=N;b++){ C ab=u[a+N]*u[b+N]; double mab=(a==b)?1:2; C t=0;
    int lo=a+b-N; if(lo<-N)lo=-N; int hi=a+b+N; if(hi>N)hi=N;
    for(int c=lo;c<=hi;c++){int d=a+b-c; if(c==a||c==b)continue; double D=(double)c*c+(double)d*d-(double)a*a-(double)b*b; double Psi=w[c+N]+w[d+N]-w[a+N]-w[b+N]; t+=Psi/D*conj(u[c+N]*u[d+N]);}
    s+=mab*creal(ab*t);}
  free(w); return -0.5*s;}
int main(int argc,char**argv){
  double A=atof(argv[1]); int M=atoi(argv[2]); double c2=atof(argv[3]); double T=atof(argv[4]); double cfl=atof(argv[5]); double ds=atof(argv[6]);
  int seeds=atoi(argv[7]); int nN=argc-8; int NN[16]; for(int i=0;i<nN;i++)NN[i]=atoi(argv[8+i]);
  int tasks=seeds*nN; double *res=calloc(tasks*10,sizeof(double));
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
    double h=cfl/((double)N*N); long steps=(long)ceil(T/h); h=T/steps; long every=(long)fmax(1,round(ds/h));
    for(int i=0;i<L;i++){int n=i-N; Eh[i]=cexp(-I*(double)n*n*h/2); E1[i]=cexp(-I*(double)n*n*h);}
    #define F(x,k) do{ for(int g_=0;g_<G;g_++)in[g_]=0; for(int i=0;i<L;i++){int n=i-N; in[(n+G)%G]=(x)[i];} fftw_execute(pb); \
      for(int g_=0;g_<G;g_++){double y=creal(out[g_])*creal(out[g_])+cimag(out[g_])*cimag(out[g_]); out[g_]*=(y+c2*y*y);} fftw_execute(pf); \
      for(int i=0;i<L;i++){int n=i-N; (k)[i]=-I*in[(n+G)%G]/G;} }while(0)
    for(int i=0;i<L;i++)I0[i]=creal(u[i]*conj(u[i]));
    double s0=S1(u,N,M,A),supE=0,sup2=0; double*r=res+10*task; double cp[5]={T/1000,T/100,T/10,T/2,T};
    for(long t=1;t<=steps;t++){
      F(u,k1); for(int i=0;i<L;i++) w[i]=Eh[i]*(u[i]+0.5*h*k1[i]);
      F(w,k2); for(int i=0;i<L;i++) w[i]=Eh[i]*u[i]+0.5*h*k2[i];
      F(w,k3); for(int i=0;i<L;i++) w[i]=E1[i]*u[i]+h*Eh[i]*k3[i];
      F(w,k4); for(int i=0;i<L;i++) u[i]=E1[i]*u[i]+h/6*(E1[i]*k1[i]+2*Eh[i]*(k2[i]+k3[i])+k4[i]);
      if(t%every==0||t==steps){ double e=0; for(int i=0;i<L;i++)e+=(creal(u[i]*conj(u[i]))-I0[i])*wt[i]; double s=S1(u,N,M,A); if(fabs(e)>supE)supE=fabs(e); if(fabs(e-(s-s0))>sup2)sup2=fabs(e-(s-s0)); for(int q=0;q<5;q++) if(t*h<=cp[q]*(1+1e-12)){r[2*q]=supE;r[2*q+1]=sup2;} }
    }
    
  }
  printf("A=%g M=%d c2=%g T=%g sample=%g   columns: for [0,T/1000], [0,T/100], [0,T/10], [0,T/2], [0,T]: sup|dE|, sup|d(E-S1)|\n",A,M,c2,T,ds);
  for(int s=0;s<seeds;s++)for(int i=0;i<nN;i++){double*r=res+10*(s*nN+i);printf("seed %2d N=%4d ",s,NN[i]);for(int q=0;q<5;q++)printf("  %.6f %.6f",r[2*q],r[2*q+1]);printf("\n");}
  for(int i=0;i<nN;i++){printf("mean    N=%4d ",NN[i]);for(int q=0;q<5;q++){double a=0,b=0;for(int s=0;s<seeds;s++){a+=res[10*(s*nN+i)+2*q];b+=res[10*(s*nN+i)+2*q+1];}printf("  %.6f %.6f",a/seeds,b/seeds);}printf("\n");}
}
