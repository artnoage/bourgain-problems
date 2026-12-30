// Joint law of eigenvalue counts of H_n in windows E0 + (x_{l-1}, x_l]/n ; Sturm counts, vectorised over VL samples.
// Also the block-cut failure probability P(X_n(I) != X^(1)(I)+X^(2)(I)) for the cut at c = n/2.
// usage: poisson lambda E0 n samples seed x0 x1 ... xs
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#define VL 8
#define MAXE 8
typedef double vd[VL];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct {uint64_t s[4];} rng;
static inline uint64_t nxt(rng*r){uint64_t*s=r->s;uint64_t res=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
int main(int argc,char**argv){
  double lam=atof(argv[1]),E0=atof(argv[2]);int n=atoi(argv[3]);long S=atol(argv[4]);uint64_t seed=strtoull(argv[5],0,10);
  int ne=argc-6;double E[MAXE];for(int i=0;i<ne;i++)E[i]=E0+atof(argv[6+i])/n;
  rng r;for(int i=0;i<4;i++)r.s[i]=sm(&seed);
  static long hist[MAXE][12];static long joint[12][12];double m1[MAXE]={0},m2[MAXE]={0},mm=0;long fail[MAXE]={0},failneg=0,failpos=0;long tot=0;
  int c=n/2;
  double *V=aligned_alloc(64,sizeof(double)*VL*(size_t)n);
  for(long it=0;it<S/VL;it++){
    for(int j=0;j<n;j++){uint64_t w=nxt(&r);for(int k=0;k<VL;k++)V[(size_t)j*VL+k]=((w>>(k*7+3))&1)?lam:-lam;}
    double cnt[MAXE][VL],ca[MAXE][VL],cb[MAXE][VL];
    for(int e=0;e<ne;e++){
      double d[VL],g[VL],q[VL],h[VL];for(int k=0;k<VL;k++){d[k]=INFINITY;g[k]=INFINITY;q[k]=0;h[k]=0;}
      double Ee=E[e];
      for(int j=0;j<c;j++){double*v=V+(size_t)j*VL;for(int k=0;k<VL;k++){d[k]=v[k]-Ee-1.0/d[k];q[k]+=d[k]<0?1.0:0.0;}}
      for(int k=0;k<VL;k++)ca[e][k]=q[k];
      for(int j=c;j<n;j++){double*v=V+(size_t)j*VL;for(int k=0;k<VL;k++){d[k]=v[k]-Ee-1.0/d[k];q[k]+=d[k]<0?1.0:0.0;g[k]=v[k]-Ee-1.0/g[k];h[k]+=g[k]<0?1.0:0.0;}}
      for(int k=0;k<VL;k++){cnt[e][k]=q[k];cb[e][k]=h[k];}
    }
    for(int k=0;k<VL;k++){
      int x[MAXE];
      for(int e=1;e<ne;e++){x[e]=(int)(cnt[e][k]-cnt[e-1][k]);int y=(int)(ca[e][k]-ca[e-1][k]+cb[e][k]-cb[e-1][k]);
        hist[e][x[e]>11?11:x[e]]++;m1[e]+=x[e];m2[e]+=(double)x[e]*(x[e]-1);if(x[e]!=y){fail[e]++;}}
      if(ne>2){joint[x[1]>11?11:x[1]][x[2]>11?11:x[2]]++;mm+=(double)x[1]*x[2];}
      tot++;
    }
  }
  printf("lambda=%g E0=%g n=%d samples=%ld\n",lam,E0,n,tot);
  for(int e=1;e<ne;e++){double a=m1[e]/tot;printf("window (%s,%s]: mean=%.5f  E X(X-1)=%.5f  mean^2=%.5f  P(cut fails)=%.5f\n   P(k):",argv[5+e],argv[6+e],a,m2[e]/tot,a*a,(double)fail[e]/tot);
    for(int k=0;k<7;k++)printf(" %.5f",(double)hist[e][k]/tot);
    printf("\n   Poisson(mean):");double p=exp(-a);for(int k=0;k<7;k++){printf(" %.5f",p);p*=a/(k+1);}printf("\n");}
  if(ne>2){double a=m1[1]/tot,b=m1[2]/tot;printf("E X1X2=%.5f  product of means=%.5f\n",mm/tot,a*b);double tv=0;double pa=exp(-a);for(int i=0;i<11;i++){double pb=exp(-b);for(int j=0;j<11;j++){tv+=fabs((double)joint[i][j]/tot-pa*pb);pb*=b/(j+1);}pa*=a/(i+1);}printf("total variation distance (joint law of the first two windows, product Poisson with these means): %.5f\n",tv/2);}
  return 0;}
