// slope (ell_{2n}-ell_n)/n on an energy grid for the Mirsky measure; search for small L(E). usage: lmin lambda nwin seed k a b m
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t rnd(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,24)^b^(b<<16);s[1]=rotl(b,37);return r;}
int main(int c,char**v){
  double lam=atof(v[1]);int W=atoi(v[2]);uint64_t sd=strtoull(v[3],0,10);int k=atoi(v[4]);double A=atof(v[5]),B=atof(v[6]);int m=atoi(v[7]);
  s[0]=sd*0x9E3779B97F4A7C15ULL+1;s[1]=sd^0xD1B54A32D192ED03ULL;for(int i=0;i<50;i++)rnd();
  int P=1500000;char*comp=calloc(P+1,1);int*pr=malloc(sizeof(int)*200000);int np=0;
  for(int i=2;i<=P;i++){if(!comp[i]){pr[np++]=i;for(long j=(long)i*i;j<=P;j+=i)comp[j]=1;}}
  long n=1L<<k;char*z=malloc(2*n+1);double*S1=calloc(m,8),*S2=calloc(m,8),*Q=calloc(m,8);
  for(int w=0;w<W;w++){
    uint64_t x=1000000000000ULL+rnd()%1000000000000ULL;memset(z,1,2*n+1);
    for(int i=0;i<np;i++){uint64_t p2=(uint64_t)pr[i]*pr[i];if(p2>x+2*n)break;uint64_t r=(p2-(x%p2))%p2;if(r==0)r=p2;for(uint64_t j=r;j<=(uint64_t)2*n;j+=p2)z[j]=0;}
    for(int e=0;e<m;e++){double E=A+(B-A)*(e+0.5)/m;double a=1,b=0,cc=0,d=1,lg=0,l1=0;
      for(long j=1;j<=2*n;j++){double t=E-(z[j]?lam:0.);double a2=t*a-cc,b2=t*b-d;cc=a;d=b;a=a2;b=b2;
        if((j&15)==0){double q=fabs(a)+fabs(b)+fabs(cc)+fabs(d);if(q>1e100){a/=q;b/=q;cc/=q;d/=q;lg+=log(q);}}
        if(j==n)l1=0.5*log(a*a+b*b+cc*cc+d*d)+lg;}
      double l2=0.5*log(a*a+b*b+cc*cc+d*d)+lg;S1[e]+=l1/W;S2[e]+=l2/W;Q[e]+=(l2-l1)*(l2-l1)/W;}
  }
  double mn=1e9;int im=0;int neg=0;
  for(int e=0;e<m;e++){double sl=(S2[e]-S1[e])/n;double sderr=sqrt(fmax(0,Q[e]-(S2[e]-S1[e])*(S2[e]-S1[e]))/W)/n;if(sl<mn){mn=sl;im=e;}if(sl<3*sderr)neg++;}
  printf("lambda=%g n=2^%d windows=%d grid %d on [%g,%g]: min slope %.3e at E=%.4f (ell_n=%.3f, ell_2n=%.3f there); slopes below 3 std.err.: %d\n",lam,k,W,m,A,B,mn,A+(B-A)*(im+0.5)/m,S1[im],S2[im],neg);
  // 5 smallest
  for(int r=0;r<5;r++){double q=1e9;int ii=-1;for(int e=0;e<m;e++){double sl=(S2[e]-S1[e])/n;if(sl<q){q=sl;ii=e;}}printf("   E=%.4f slope=%.3e ell_2n/2n=%.3e\n",A+(B-A)*(ii+0.5)/m,q,S2[ii]/(2*n));S2[ii]=1e18;}
  return 0;}
