// longest strictly convex chain (graph of a strictly convex function) in P_L = {({k1 w1},{k2 w2}) : |k_i|<=L}
// also: maximal multiplicity of an increment, number of collinear points on sloped lines
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef long double ld;
typedef struct {ld x,y; int k1,k2;} P;
static int cmp(const void*a,const void*b){const P*p=a,*q=b; if(p->x<q->x) return -1; if(p->x>q->x) return 1; return (p->y<q->y)?-1:(p->y>q->y);}
int main(int argc,char**argv){
  int L=atoi(argv[1]); ld w1=strtold(argv[2],0), w2=strtold(argv[3],0);
  int n=(2*L+1)*(2*L+1); P*p=malloc(n*sizeof(P)); int c=0;
  for(int a=-L;a<=L;a++) for(int b=-L;b<=L;b++){ld x=a*w1; x-=floorl(x); ld y=b*w2; y-=floorl(y); p[c].x=x;p[c].y=y;p[c].k1=a;p[c].k2=b;c++;}
  qsort(p,n,sizeof(P),cmp);
  // dp[i][j] = longest convex chain ending with edge i->j, x_i<x_j. For each i sort incoming edges by slope and outgoing edges by slope.
  unsigned short *dp=calloc((size_t)n*n,sizeof(unsigned short));
  int best=2;
  typedef struct{ld s;int id;} S;
  S*in=malloc(n*sizeof(S)),*out=malloc(n*sizeof(S));
  int cs(const void*a,const void*b){ld u=((S*)a)->s,v=((S*)b)->s; return (u>v)-(u<v);}
  for(int j=0;j<n;j++){
    int ni=0,no=0;
    for(int i=0;i<n;i++){ if(p[i].x<p[j].x-1e-15L){in[ni].s=(p[j].y-p[i].y)/(p[j].x-p[i].x);in[ni++].id=i;} else if(p[i].x>p[j].x+1e-15L){out[no].s=(p[i].y-p[j].y)/(p[i].x-p[j].x);out[no++].id=i;} }
    qsort(in,ni,sizeof(S),cs); qsort(out,no,sizeof(S),cs);
    int q=0; int mx=1;
    for(int o=0;o<no;o++){ while(q<ni && in[q].s<out[o].s-1e-13L){int v=dp[(size_t)in[q].id*n+j]; if(v>mx)mx=v; q++;} dp[(size_t)j*n+out[o].id]=mx+1; if(mx+1>best)best=mx+1; }
  }
  printf("L=%d n=%d longest strictly convex chain=%d  /L^{2/3}=%.3Lf /L^{0.7}=%.3Lf\n",L,n,best,best/powl(L,2.0L/3),best/powl(L,0.7L));
  return 0;}
