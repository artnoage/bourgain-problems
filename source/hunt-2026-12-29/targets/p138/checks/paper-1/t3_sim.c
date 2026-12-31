// Galerkin NLS i u_t = -u_xx + (b|u|^2 + c|u|^4)u on modes |n|<=N, Strang splitting with own radix-2 FFT
// tracks E_N = sum |u_n|^2 W(n)/A, with W(n)=max(1,|n|)^M (kind 0) or exp(M(1+log n)^{1.5}..)(kind 1)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
static int L; static cd *tw; static int *rev;
static void fft_init(int l){L=l;tw=malloc(sizeof(cd)*L);rev=malloc(sizeof(int)*L);int lg=0;while((1<<lg)<L)lg++;for(int i=0;i<L;i++){tw[i]=cexp(-2*M_PI*I*i/L);int r=0;for(int j=0;j<lg;j++)if(i>>j&1)r|=1<<(lg-1-j);rev[i]=r;}}
static void fft(cd*a,int inv){for(int i=0;i<L;i++)if(i<rev[i]){cd t=a[i];a[i]=a[rev[i]];a[rev[i]]=t;}
 for(int len=2;len<=L;len<<=1){int h=len/2,st=L/len;for(int i=0;i<L;i+=len)for(int j=0;j<h;j++){cd w=tw[j*st];if(inv)w=conj(w);cd x=a[i+j],y=a[i+j+h]*w;a[i+j]=x+y;a[i+j+h]=x-y;}}}
static double b,c;static int N;
// vector field of the non-linear part: du/dt = -i P_N[(b|u|^2+c|u|^4)u]
static void nl(const cd*u,cd*out,cd*buf){memset(buf,0,sizeof(cd)*L);for(int n=-N;n<=N;n++)buf[(n+L)%L]=u[n+N];fft(buf,1);for(int j=0;j<L;j++){double r=creal(buf[j])*creal(buf[j])+cimag(buf[j])*cimag(buf[j]);buf[j]*=(b*r+c*r*r);}fft(buf,0);for(int n=-N;n<=N;n++)out[n+N]=-I*buf[(n+L)%L]/L;}
int main(int argc,char**argv){
 N=atoi(argv[1]);double M=atof(argv[2]);double A=atof(argv[3]);b=atof(argv[4]);c=atof(argv[5]);double T=atof(argv[6]);double dt=atof(argv[7]);int seed=atoi(argv[8]);int ns=atoi(argv[9]);int kind=argc>10?atoi(argv[10]):0;
 int l=1;while(l<6*N+2)l<<=1;fft_init(l);
 int d=2*N+1;cd*u=malloc(sizeof(cd)*d),*k1=malloc(sizeof(cd)*d),*k2=malloc(sizeof(cd)*d),*k3=malloc(sizeof(cd)*d),*k4=malloc(sizeof(cd)*d),*tmp=malloc(sizeof(cd)*d),*ph=malloc(sizeof(cd)*d),*buf=malloc(sizeof(cd)*L);double*W=malloc(sizeof(double)*d);
 for(int n=-N;n<=N;n++){double w=abs(n)<1?1:abs(n);double t=log(w);W[n+N]=kind==0?exp(M*t):exp(M*(pow(1+t,1.5)-1)/1.5);ph[n+N]=cexp(-I*(double)n*n*dt/2);}
 for(int s=0;s<ns;s++){srand48(seed+s);
  double E0=0,m0=0;
  for(int i=0;i<d;i++){double e=-log(1-drand48());double th=2*M_PI*drand48();u[i]=sqrt(A*e/W[i])*cexp(I*th);E0+=e;m0+=A*e/W[i];}
  double Emin=E0,Emax=E0,relmax=0;cd*u0=malloc(sizeof(cd)*d);memcpy(u0,u,sizeof(cd)*d);
  double *amin=malloc(sizeof(double)*d),*amax=malloc(sizeof(double)*d);for(int i=0;i<d;i++)amin[i]=amax[i]=pow(cabs(u[i]),2);
  long steps=(long)(T/dt);int every=7;double E1=E0,E2=E0; // running extremes at T/10
  for(long k=1;k<=steps;k++){
   for(int i=0;i<d;i++)u[i]*=ph[i];
   // RK4 for the (small) non-linear part
   nl(u,k1,buf);for(int i=0;i<d;i++)tmp[i]=u[i]+dt/2*k1[i];nl(tmp,k2,buf);for(int i=0;i<d;i++)tmp[i]=u[i]+dt/2*k2[i];nl(tmp,k3,buf);for(int i=0;i<d;i++)tmp[i]=u[i]+dt*k3[i];nl(tmp,k4,buf);
   for(int i=0;i<d;i++)u[i]+=dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]);
   for(int i=0;i<d;i++)u[i]*=ph[i];
   if(k%every==0){double E=0;for(int i=0;i<d;i++){double a=creal(u[i])*creal(u[i])+cimag(u[i])*cimag(u[i]);E+=a*W[i]/A;if(a<amin[i])amin[i]=a;if(a>amax[i])amax[i]=a;}
    if(E<Emin)Emin=E;if(E>Emax)Emax=E;}
   if(k==steps/10){E1=Emin;E2=Emax;}
  }
  double m1=0;for(int i=0;i<d;i++)m1+=pow(cabs(u[i]),2);
  double sumosc=0;for(int i=0;i<d;i++)sumosc+=(amax[i]-amin[i])*W[i]/A;
  printf("N=%d M=%g A=%g seed=%d E0=%.4f oscE(T/10)=%.5f oscE(T)=%.5f sum_of_osc_of_single_terms=%.4f 8*sqrt(A)=%.4f mass drift %.2e\n",N,M,A,seed+s,E0,E2-E1,Emax-Emin,sumosc,8*sqrt(A),m1/m0-1);fflush(stdout);
 }
}
