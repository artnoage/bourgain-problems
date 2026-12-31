/* Proposition 6.1 / 7.1, mechanism: S_k(eta) = sum over bins |E[ |B_1..B_k z^|^{i eta} ; B_1..B_k z0 in bin ]| = sup over F (constant on bins, |F|<=1)
   of |(L_eta^k F)(z0)|.  The proof gives decay for k = 2 (not for k = 1).  B = W_{T_b}, b >= 70 log|eta|.  Monte Carlo, no proof. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <complex.h>
#include <string.h>
#include <omp.h>
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct{uint64_t s[4];}rng;
static inline uint64_t nxt(rng*r){uint64_t*s=r->s;uint64_t res=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static void seed(rng*r,uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t y=z;y=(y^(y>>30))*0xbf58476d1ce4e5b9ULL;y=(y^(y>>27))*0x94d049bb133111ebULL;r->s[i]=y^(y>>31);}}
#define NB 120
#define NE 8
#define MAXL 400000
/* sample B, apply to unit vector v (in place), return log|B v| */
static double step(rng*r,double E,double lam,double b,double*v,signed char*w){
  double a=1,c=0,d=0,f=1; /* W = [[a,c],[d,f]] , rows */
  double lg=0;int n=0;uint64_t bits=0;int left=0;
  for(;;){
    if(!left){bits=nxt(r);left=64;}
    int s=(bits&1)?1:-1;bits>>=1;left--;
    w[n++]=s;double x=E-s*lam;
    /* W <- W * [[x,-1],[1,0]] */
    double a2=a*x+c,c2=-a,d2=d*x+f,f2=-d;a=a2;c=c2;d=d2;f=f2;
    double hs=a*a+c*c+d*d+f*f;
    if(hs>1e200){a*=1e-100;c*=1e-100;d*=1e-100;f*=1e-100;lg+=100*log(10.0);hs*=1e-200;}
    /* ||W||^2 = (hs + sqrt(hs^2-4))/2 for det 1 ; for large norm = hs */
    double u=(lg>0)?log(hs)+2*lg:log((hs+sqrt(fmax(0,hs*hs-4)))/2);
    if(u>=b||n>=MAXL)break;
  }
  double p=v[0],q=v[1],L=0;
  for(int i=n-1;i>=0;i--){double x=E-w[i]*lam;double p2=x*p-q;q=p;p=p2;double m=p*p+q*q;if(m>1e100||m<1e-100){double k=1/sqrt(m);p*=k;q*=k;L-=log(k);}}
  double m=sqrt(p*p+q*q);v[0]=p/m;v[1]=q/m;return L+log(m);
}
int main(void){
  double etas[NE]={2,4,8,16,32,64,128,256};
  double b=70*log(256.0);
  double cases[3][2]={{0.5,0.3},{0.5,1.9},{0.7,0.0}};
  for(int ic=0;ic<3;ic++){
    double lam=cases[ic][0],E=cases[ic][1];long M=600000;
    static double complex acc[3][NE][NB];memset(acc,0,sizeof acc);
    #pragma omp parallel
    {
      rng r;seed(&r,991*ic+omp_get_thread_num()+5);signed char*w=malloc(MAXL);
      static __thread double complex loc[3][NE][NB];memset(loc,0,sizeof loc);
      #pragma omp for
      for(long i=0;i<M;i++){
        double v[2]={cos(0.7),sin(0.7)},L=0;
        for(int k=0;k<3;k++){
          L+=step(&r,E,lam,b,v,w);
          double th=atan2(v[1],v[0]);if(th<0)th+=M_PI;int j=(int)(th/M_PI*NB);if(j>=NB)j=NB-1;
          double t=L-(k+1)*b/2;
          for(int e=0;e<NE;e++)loc[k][e][j]+=cexp(I*etas[e]*t);
        }
      }
      #pragma omp critical
      for(int k=0;k<3;k++)for(int e=0;e<NE;e++)for(int j=0;j<NB;j++)acc[k][e][j]+=loc[k][e][j];
      free(w);
    }
    printf("lambda=%.2f E=%.2f b=%.0f  samples=%ld  noise level ~ %.4f\n   eta:",lam,E,b,M,sqrt((double)NB/M)*0.886);
    for(int e=0;e<NE;e++)printf(" %8.0f",etas[e]);
    for(int k=0;k<3;k++){printf("\n   S_%d:",k+1);for(int e=0;e<NE;e++){double s=0;for(int j=0;j<NB;j++)s+=cabs(acc[k][e][j]);printf(" %8.4f",s/M);}}
    printf("\n");fflush(stdout);
  }
}
