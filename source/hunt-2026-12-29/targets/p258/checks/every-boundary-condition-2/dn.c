/* Lemma 3.11, Step 1 for V = lambda mu^2 (evidence only): sup over a grid of |sigma_N((-inf,E]) - k((-inf,E])| with k replaced by sigma_{Nref};
   D_N (intervals) is at most twice this.  Sturm counts.  Also S_n/G of Proposition 3.8. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
int main(int c,char**v){
  double lam=atof(v[1]); long Nref=300000000L; unsigned char*sf=malloc(Nref+1); memset(sf,1,Nref+1);
  for(long p=2;p*p<=Nref;p++){ int pr=1; for(long q=2;q*q<=p;q++) if(p%q==0){pr=0;break;} if(pr) for(long m=p*p;m<=Nref;m+=p*p) sf[m]=0; }
  int K=400; double lo=fmin(-2,lam-2)-0.01,hi=fmax(2,lam+2)+0.01; int nN=0; long Ns[40]; for(long N=100;N<Nref;N*=10) Ns[nN++]=N; Ns[nN++]=Nref;
  double (*F)[40]=calloc(K,sizeof(*F));
  #pragma omp parallel for schedule(dynamic)
  for(int k=0;k<K;k++){ double E=lo+(hi-lo)*(k+0.5)/K+1e-7*k; double d=1e300; long cnt=0; int j=0; double e0=E,e1=E-lam;
    for(long n=1;n<=Nref;n++){ d=(sf[n]?e1:e0)-1/d; if(d==0)d=1e-300; cnt+=d>0; if(n==Ns[j]){F[k][j]=(double)cnt/n;j++;} } }
  printf("lambda=%g\n",lam);
  for(int j=0;j<nN-1;j++){ double m=0; for(int k=0;k<K;k++) m=fmax(m,fabs(F[k][j]-F[k][nN-1])); double L=log(log((double)Ns[j]));
    printf("N=%10ld  sup|F_N-F_ref|=%.3e   *loglogN=%.3e   *sqrt(N)=%.3f\n",Ns[j],m,m*L,m*sqrt((double)Ns[j])); }
  return 0; }
