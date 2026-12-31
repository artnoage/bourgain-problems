/* Sturm count: number of eigenvalues of h_{[1,n]}(x) below e_1..e_m, potential sum_k c_k cos(2 pi k t)+s_k sin(2 pi k t), t = x+j*om.
   usage: ids n x K c1 s1 .. cK sK m e1 .. em     (Auditor 1; numerical test, not a proof) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MM 32
int main(int argc,char**argv){
  long n=atol(argv[1]); double x=atof(argv[2]); int K=atoi(argv[3]); double c[8],s[8]; int p=4;
  for(int k=0;k<K;k++){c[k]=atof(argv[p++]);s[k]=atof(argv[p++]);}
  int m=atoi(argv[p++]); double e[MM],d[MM]; long cnt[MM];
  for(int i=0;i<m;i++){e[i]=atof(argv[p++]);d[i]=INFINITY;cnt[i]=0;}
  for(int i=m;i<MM;i++){e[i]=0;d[i]=INFINITY;cnt[i]=0;}
  const double tp=6.283185307179586476925286766559; long double om=(sqrtl(5.0L)-1)/2;
  long B=4096;
  for(long j0=1;j0<=n;j0+=B){
    long j1=j0+B-1; if(j1>n)j1=n;
    long double t0=(long double)x+j0*om; t0-=floorl(t0);
    double cr=cos(tp*(double)t0),ci=sin(tp*(double)t0),rr=cos(tp*(double)om),ri=sin(tp*(double)om);
    long cc[MM]={0};
    for(long j=j0;j<=j1;j++){
      double v=0,pr=1,pi=0;
      for(int k=0;k<K;k++){double a=pr*cr-pi*ci,b=pr*ci+pi*cr;pr=a;pi=b;v+=c[k]*pr+s[k]*pi;}
      for(int i=0;i<MM;i++){double t=v-e[i]-1.0/d[i]; if(t==0)t=1e-300; d[i]=t; cc[i]+=(t<0);}
      double a=cr*rr-ci*ri,b=cr*ri+ci*rr;cr=a;ci=b;
    }
    for(int i=0;i<MM;i++)cnt[i]+=cc[i];
  }
  for(int i=0;i<m;i++)printf("%ld ",cnt[i]); printf("\n"); return 0;
}
