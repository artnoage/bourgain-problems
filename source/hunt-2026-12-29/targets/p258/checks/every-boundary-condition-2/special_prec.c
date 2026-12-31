/* Group (h) in Section 4 of the report, control of special.c (evidence only). If L(E)=0 at a special pair, rounding errors alone give a positive slope of the order c/log(1/eps),
   eps = unit roundoff (this happens in polymer.c at E=0). Such a slope would change by a factor of about 2 between double (2^-53) and quadruple precision (2^-113).
   Here log|M_N x0| for V = lambda mu^2 on [1,N] is computed in both precisions for the 300 pairs of special.c, with E and E-lambda computed in the same precision. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <quadmath.h>
#define RUN(NAME,T,ABS,LOG) static double NAME(T x,T y,const unsigned char*sf,long N){ T a=(T)3/10,b=(T)9/10; T l=0; \
  for(long n=1;n<=N;n++){ T e=sf[n]?y:x; T u=e*a-b; b=a;a=u; if((n&31)==0){ T m=ABS(a)+ABS(b); l+=LOG(m); a/=m;b/=m; } } return (double)(l/N); }
RUN(rd,double,fabs,log)
RUN(rq,__float128,fabsq,logq)
int main(int argc,char**argv){
  long N=argc>1?atol(argv[1]):30000000L; unsigned char*sf=malloc(N+1); memset(sf,1,N+1);
  for(long p=2;p*p<=N;p++){ int pr=1; for(long q=2;q*q<=p;q++) if(p%q==0){pr=0;break;} if(pr) for(long m=p*p;m<=N;m+=p*p) sf[m]=0; }
  int Q[8]={2,3,4,5,6,8,10,12}; int K[60],D[60]; int nx=0;
  for(int i=0;i<8;i++) for(int k=1;k<Q[i];k++){ int a=k,b=Q[i]; while(b){int t=a%b;a=b;b=t;} if(a==1){K[nx]=k;D[nx]=Q[i];nx++;} }
  K[nx]=0;D[nx]=1;nx++; K[nx]=1;D[nx]=1;nx++;
  static double XD[60]; static __float128 XQ[60];
  for(int i=0;i<nx;i++){ XQ[i]=2*cosq(M_PIq*K[i]/D[i]); if(D[i]==2) XQ[i]=0; if(D[i]==3) XQ[i]=K[i]==1?1:-1; if(D[i]==1) XQ[i]=K[i]?-2:2; XD[i]=(double)XQ[i]; }
  int np=0; static int I[4000],J[4000]; static double A[4000],B[4000];
  for(int i=0;i<nx;i++)for(int j=0;j<nx;j++) if(XD[i]-XD[j]>1e-9){I[np]=i;J[np]=j;np++;}
  #pragma omp parallel for schedule(dynamic)
  for(int k=0;k<np;k++){ A[k]=rd(XD[I[k]],XD[J[k]],sf,N); B[k]=rq(XQ[I[k]],XQ[J[k]],sf,N); }
  double mx=0; int mk=0; for(int k=0;k<np;k++){ double r=fabs(A[k]/B[k]-1); if(r>mx){mx=r;mk=k;} }
  printf("%d pairs, N=%ld: largest relative difference of the slopes in double and quadruple precision = %.2e at E=2cos(%dpi/%d), E-lambda=2cos(%dpi/%d)\n",np,N,mx,K[I[mk]],D[I[mk]],K[J[mk]],D[J[mk]]);
  int cnt=0; for(int k=0;k<np;k++) if(fabs(A[k]/B[k]-1)>1e-6) cnt++;
  printf("pairs with a relative difference > 1e-6: %d\n",cnt);
  for(int r=0;r<12;r++){ int b=-1; for(int k=0;k<np;k++) if(B[k]<1e8&&(b<0||B[k]<B[b])) b=k; printf("E=2cos(%dpi/%d) E-lambda=2cos(%dpi/%d): double %.9e  quadruple %.9e  N*slope=%.1f\n",K[I[b]],D[I[b]],K[J[b]],D[J[b]],A[b],B[b],N*B[b]); B[b]=1e9; }
  return 0; }
