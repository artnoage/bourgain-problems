// ell_n(E) for the Mirsky measure: windows of mu^2 at random places x of size about 1e12.
// usage: mirsky lambda nwin seed kmax E1 E2 ...
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t rnd(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,24)^b^(b<<16);s[1]=rotl(b,37);return r;}
int main(int c,char**v){
  double lam=atof(v[1]);int W=atoi(v[2]);uint64_t sd=strtoull(v[3],0,10);int kmax=atoi(v[4]);int m=c-5;
  double*E=malloc(m*sizeof(double));for(int i=0;i<m;i++)E[i]=atof(v[5+i]);
  s[0]=sd*0x9E3779B97F4A7C15ULL+1;s[1]=sd^0xD1B54A32D192ED03ULL;for(int i=0;i<50;i++)rnd();
  int P=1500000;char*comp=calloc(P+1,1);int*pr=malloc(sizeof(int)*200000);int np=0;
  for(int i=2;i<=P;i++){if(!comp[i]){pr[np++]=i;for(long j=(long)i*i;j<=P;j+=i)comp[j]=1;}}
  long n=1L<<kmax;char*z=malloc(n+1);
  double*sum=calloc((kmax+1)*m,sizeof(double)),*sq=calloc((kmax+1)*m,sizeof(double));double dens=0;
  for(int w=0;w<W;w++){
    uint64_t x=1000000000000ULL+rnd()%1000000000000ULL;
    memset(z,1,n+1);
    for(int i=0;i<np;i++){uint64_t p2=(uint64_t)pr[i]*pr[i];if(p2>x+n)break;uint64_t r=(p2-(x%p2))%p2; // x+r = 0 mod p2
      if(r==0)r=p2; for(uint64_t j=r;j<=(uint64_t)n;j+=p2)z[j]=0;}
    for(long j=1;j<=n;j++)dens+=z[j];
    for(int e=0;e<m;e++){
      double a=1,b=0,cc=0,d=1,lg=0;int k=0;
      for(long j=1;j<=n;j++){double t=E[e]-(z[j]?lam:0.);double a2=t*a-cc,b2=t*b-d;cc=a;d=b;a=a2;b=b2;
        double mx=fabs(a)+fabs(b);if(mx>1e100||mx<1e-100){double q=1/(mx+fabs(cc)+fabs(d));a*=q;b*=q;cc*=q;d*=q;lg-=log(q);}
        if(j==(1L<<k)){double hs=a*a+b*b+cc*cc+d*d;double nl; 
          // operator norm from HS norm: with M=e^{lg}(a b;c d), det M=1: s1^2+s2^2=HS, s1 s2=1
          double L2=log(hs)+2*lg; if(L2>50)nl=L2/2;else{double H=exp(L2);nl=0.5*log((H+sqrt(H*H-4>0?H*H-4:0))/2);}
          sum[k*m+e]+=nl;sq[k*m+e]+=nl*nl;k++;}
      }}
  }
  printf("# lambda=%g windows=%d density of squarefree=%.6f (6/pi^2=0.607927)\n",lam,W,dens/((double)W*n));
  for(int e=0;e<m;e++){printf("E=%9.5f:",E[e]);for(int k=4;k<=kmax;k++){double mu=sum[k*m+e]/W,sd=sqrt(fmax(0,sq[k*m+e]/W-mu*mu)/W);double N=(double)(1L<<k);
      printf(" %.3f(%.0e)[%.2f]",mu,sd,mu/(sqrt(N)/log(N)));}printf("\n");}
  printf("# columns n=2^4..2^%d: mean of log||M_n|| (standard error) [ratio to sqrt(n)/log n]\n",kmax);
  return 0;}
