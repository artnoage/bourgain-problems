/* evidence only: P(X_n(I)>=2) against (n|I|+|I|^{3/4} log(1/|I|))^2, fair signs, near and across the band edge */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct{uint64_t s[4];}rng;
static inline uint64_t nx(rng*r){uint64_t*s=r->s,res=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
int main(int c,char**v){
  double lam=atof(v[1]),E0=atof(v[2]),len=atof(v[3]);int n=atoi(v[4]);long M=atol(v[5]);uint64_t seed=strtoull(v[6],0,10);
  double a=E0-len/2,b=E0+len/2;
  rng r;for(int i=0;i<4;i++)r.s[i]=sm(&seed);
  long c1=0,c2=0;double S=0;
  for(long k=0;k<M;k++){
    double qa=1,qb=1;int na=0,nb=0;uint64_t w=0;int left=0;
    /* Sturm: number of eigenvalues > E = number of negative pivots of E-H */
    for(int j=0;j<n;j++){
      if(!left){w=nx(&r);left=64;}
      double x=(w&1)?lam:-lam;w>>=1;left--;
      if(j==0){qa=a-x;qb=b-x;}else{qa=a-x-1/qa;qb=b-x-1/qb;}
      if(qa==0)qa=1e-300; if(qb==0)qb=1e-300;
      na+=qa<0;nb+=qb<0;
    }
    int X=na-nb;S+=X;c1+=X>=1;c2+=X>=2;
  }
  double g=n*len+pow(len,.75)*log(1/len);
  printf("lam=%.3f E0=%.4f |I|=%.1e n=%d M=%ld EX=%.5f P1=%.5f P2=%.3e (+-%.1e) P2/P1^2=%.3f ratio=%.4f\n",lam,E0,len,n,M,S/M,(double)c1/M,(double)c2/M,sqrt((double)c2)/M,c1?((double)c2/M)/pow((double)c1/M,2):0.0,((double)c2/M)/(g*g));
}
