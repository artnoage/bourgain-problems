/* Proposition 12.1 against direct eigenvalue counts, and Theorem 2(b) against difference quotients.
   N(E): number of negative pivots of H_[1,L] - E (Sylvester inertia) divided by L, one long sample.
   Formula: P(0 <= lam v - E - X_{E'} - Y_E < delta) by two independent chains m -> 1/(lam v - E - m). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct{uint64_t s[4];}rng;
static inline uint64_t nxt(rng*r){uint64_t*s=r->s;uint64_t res=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static void seed(rng*r,uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t y=z;y=(y^(y>>30))*0xbf58476d1ce4e5b9ULL;y=(y^(y>>27))*0x94d049bb133111ebULL;r->s[i]=y^(y>>31);}}
int main(void){
  double lams[2]={0.5,0.25};
  for(int il=0;il<2;il++){
    double lam=lams[il];
    double P[7][2]={{-0.3,-0.1},{0.0,0.05},{0.9,1.1},{1.7,1.9},{1.95,2.05},{2.05,2.05+lam},{-2-lam,-2.0}};
    printf("lambda = %g\n",lam);
    for(int ip=0;ip<7;ip++){
      double a=P[ip][0],b=P[ip][1];
      long L=100000000L;int nt=8;double c1=0,c2=0,cf=0;
      #pragma omp parallel for reduction(+:c1,c2,cf)
      for(int t=0;t<nt;t++){
        rng r;seed(&r,1000*ip+t+77*il+1);
        double da=1e300,db=1e300;long na=0,nb=0;uint64_t w=0;int left=0;
        for(long n=0;n<L;n++){
          if(!left){w=nxt(&r);left=64;}
          double v=(w&1)?lam:-lam;w>>=1;left--;
          da=v-a-1.0/da;db=v-b-1.0/db;na+=da<0;nb+=db<0;
        }
        c1+=(double)na/L;c2+=(double)nb/L;
        double x=0.3,y=-0.2;long cnt=0;long M=100000000L;
        for(long i=0;i<M+1000;i++){
          if(left<3){w=nxt(&r);left=64;}
          x=1.0/(((w&1)?lam:-lam)-b-x);w>>=1;
          y=1.0/(((w&1)?lam:-lam)-a-y);w>>=1;
          double z=((w&1)?lam:-lam)-a-x-y;w>>=1;left-=3;
          if(i>=1000&&z>=0&&z<b-a)cnt++;
        }
        cf+=(double)cnt/M;
      }
      printf("  E=%7.3f E'=%7.3f  N(E')-N(E): count %.6f  formula %.6f  diff %+.1e\n",a,b,(c2-c1)/nt,cf/nt,(c2-c1)/nt-cf/nt);
      fflush(stdout);
    }
  }
}
