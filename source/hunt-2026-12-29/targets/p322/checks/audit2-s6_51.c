/* evidence only: inequality (5.1): P(X_n(I)>=2) <= P(max_{j<=n} Delta_j >= 1/4)^2 with lifted phases */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t s[4];
static inline uint64_t nx(void){uint64_t res=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
/* phase = k*pi + r, r in (-pi/2,pi/2]; state (x,y) direction with y=cos r>=0 kept as unit vector plus integer k */
typedef struct{double c,s;long k;}ph;   /* e_t=(cos r, sin r), cos r>=0 */
static inline void step(ph*p,double x){ /* new vector (x c - s, c), argument in [0,pi] added to k*pi */
  double X=x*p->c-p->s,Y=p->c,n=1/sqrt(X*X+Y*Y);X*=n;Y*=n;   /* argument in [0,pi]: Y>=0 */
  if(X>0||(X==0)){p->c=X;p->s=Y;}                              /* argument in [0,pi/2] */
  else{p->c=-X;p->s=-Y;p->k+=1;}                               /* argument in (pi/2,pi]: subtract pi */
}
int main(int c,char**v){
  double lam=atof(v[1]),E0=atof(v[2]),len=atof(v[3]);int n=atoi(v[4]);long M=atol(v[5]);uint64_t seed=strtoull(v[6],0,10);
  for(int i=0;i<4;i++)s[i]=sm(&seed);
  double a=E0-len/2,b=E0+len/2;long c2=0,cg=0,bad=0;
  for(long k=0;k<M;k++){
    ph A={1,0,0},B={1,0,0};uint64_t w=0;int left=0,g=0;double qa=1,qb=1;int na=0,nb=0;
    for(int j=0;j<n;j++){
      if(!left){w=nx();left=64;}
      double x=(w&1)?lam:-lam;w>>=1;left--;
      step(&A,a-x);step(&B,b-x);
      if(!g){double D=(A.k-B.k)*M_PI+atan2(A.s*B.c-A.c*B.s,A.c*B.c+A.s*B.s);if(D>=0.25)g=1;}
      if(j==0){qa=a-x;qb=b-x;}else{qa=a-x-1/qa;qb=b-x-1/qb;}
      if(qa==0)qa=1e-300;if(qb==0)qb=1e-300;na+=qa<0;nb+=qb<0;
    }
    int X=na-nb;c2+=X>=2;cg+=g;if(X>=2&&!g)bad++;
  }
  double p2=(double)c2/M,pg=(double)cg/M;
  printf("lam=%.3f E0=%.3f |I|=%.0e n=%d M=%ld P(X>=2)=%.3e P(gap)^2=%.3e quotient=%.3f bad=%ld\n",lam,E0,len,n,M,p2,pg*pg,p2/(pg*pg),bad);
}
