// N(E+kappa h)-N(E-h) by Sturm counting with common random numbers. usage: t4 lambda Ebar rho nthreads n
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
int main(int c,char**v){
  double la=atof(v[1]),Eb=atof(v[2]),rho=atof(v[3]); long n=atol(v[4]); int K=atoi(v[5]);
  int m=2*K; double E[64]; for(int k=1;k<=K;k++){double h=0.5*pow(rho,-2.0*k); E[2*(k-1)]=Eb-h; E[2*(k-1)+1]=Eb+h;}
  double tot[64]={0};
  #pragma omp parallel
  { int id=omp_get_thread_num(); uint64_t s[2]={0x9E3779B97F4A7C15ULL*(id+1)^12345,0xD1B54A32D192ED03ULL*(id+7)}; long cnt[64]={0}; double r[64]; for(int i=0;i<m;i++) r[i]=1.3+0.01*i;
    long nn=n/omp_get_num_threads(); uint64_t w=0; int left=0;
    for(long t=0;t<nn+1000;t++){ if(!left){ uint64_t a=s[0],b=s[1]; w=rotl(a+b,24)+a; b^=a; s[0]=rotl(a,24)^b^(b<<16); s[1]=rotl(b,37); left=64;} double V=(w&1)?la:-la; w>>=1; left--;
      for(int i=0;i<m;i++){ double x=E[i]-V-1.0/r[i]; if(x==0) x=1e-300; r[i]=x; if(t>=1000) cnt[i]+= (x<0);} }
    #pragma omp critical
    for(int i=0;i<m;i++) tot[i]+=(double)cnt[i];
  }
  double prev=0; double nn=(double)(n/omp_get_max_threads())*omp_get_max_threads();
  for(int k=1;k<=K;k++){ double h=0.5*pow(rho,-2.0*k); double d=(tot[2*(k-1)]-tot[2*(k-1)+1])/nn; 
    printf("k=%2d 2h=%.3e  N(E+h)-N(E-h)=%.4e  ratio to (2h)^alpha=%.4f  /4^-k=%.4f  slope=%.4f  quotient DN/(2h)=%.4f\n",k,2*h,d,d/pow(2*h,log(2)/log(rho)),d*pow(4,k), prev>0? log(d/prev)/(-2*log(rho)):0, d/(2*h)); prev=d;}
}
