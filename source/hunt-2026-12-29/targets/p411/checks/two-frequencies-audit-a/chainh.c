// longest weakly convex chain (collinear runs allowed, x strictly increasing) in P_L ; also the maximal multiplicity of one increment in it is not tracked.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long double ld;
typedef struct {ld x,y;} P;
typedef struct{ld s;int id;} S;
static int cmp(const void*a,const void*b){const P*p=a,*q=b; if(p->x<q->x) return -1; if(p->x>q->x) return 1; return (p->y<q->y)?-1:(p->y>q->y);}
static int cs(const void*a,const void*b){ld u=((S*)a)->s,v=((S*)b)->s; return (u>v)-(u<v);}
int main(int argc,char**argv){
  int L=atoi(argv[1]); ld w1=strtold(argv[2],0), w2=strtold(argv[3],0);
  int n=(2*L+1)*(2*L+1); P*p=malloc(n*sizeof(P)); int c=0;
  for(int a=-L;a<=L;a++) for(int b=-L;b<=L;b++){ld x=a*w1; x-=floorl(x); ld y=b*w2; y-=floorl(y); p[c].x=x;p[c].y=y;c++;}
  qsort(p,n,sizeof(P),cmp);
  unsigned short *dp=calloc((size_t)n*n,sizeof(unsigned short));
  int best=2; S*in=malloc(n*sizeof(S)),*out=malloc(n*sizeof(S));
  for(int j=0;j<n;j++){
    int ni=0,no=0;
    for(int i=0;i<n;i++){ if(p[i].x<p[j].x-1e-14L){in[ni].s=(p[j].y-p[i].y)/(p[j].x-p[i].x);in[ni++].id=i;} else if(p[i].x>p[j].x+1e-14L){out[no].s=(p[i].y-p[j].y)/(p[i].x-p[j].x);out[no++].id=i;} }
    qsort(in,ni,sizeof(S),cs); qsort(out,no,sizeof(S),cs);
    int q=0; int mx=1;
    for(int o=0;o<no;o++){ while(q<ni && (fabsl(out[o].s)<1e-16L ? in[q].s<-1e-15L : in[q].s<=out[o].s+1e-15L*(1+fabsl(out[o].s)))){int v=dp[(size_t)in[q].id*n+j]; if(v>mx)mx=v; q++;} dp[(size_t)j*n+out[o].id]=mx+1; if(mx+1>best)best=mx+1; }
  }
  printf("w=(%.6Lf,%.6Lf) L=%d n=%d longest weakly convex chain=%d  /L^{2/3}=%.3Lf /L^{0.7}=%.3Lf\n",w1,w2,L,n,best,best/powl(L,2.0L/3),best/powl(L,0.7L)); fflush(stdout);
  return 0;}
