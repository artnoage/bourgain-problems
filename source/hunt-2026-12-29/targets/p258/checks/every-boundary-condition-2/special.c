/* Group (h) in Section 4 of the report, targeted search (evidence only): pairs (E, E-lambda) = (2cos a, 2cos b) with rational a/pi, b/pi, or the values +-2: each one-step matrix has finite order
   (up to sign) or is parabolic, so that in the first case inverses of words are words and a cancellation L(E)=0 is conceivable (it happens for polymer measures with the same values).
   Slope (1/N) log||M_N|| for V = lambda mu^2 on [1,N], N = 3e8, with a block standard error (blocks of length 3e6). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int main(){
  long N=300000000L; unsigned char*sf=malloc(N+1); memset(sf,1,N+1);
  for(long p=2;p*p<=N;p++){ int pr=1; for(long q=2;q*q<=p;q++) if(p%q==0){pr=0;break;} if(pr) for(long m=p*p;m<=N;m+=p*p) sf[m]=0; }
  int Q[9]={2,3,4,5,6,8,10,12,1}; double X[200]; char nm[200][24]; int nx=0;
  for(int i=0;i<8;i++) for(int k=1;k<Q[i];k++){ int a=k,b=Q[i]; while(b){int t=a%b;a=b;b=t;} if(a==1){X[nx]=2*cos(M_PI*k/Q[i]); sprintf(nm[nx],"2cos(%dpi/%d)",k,Q[i]); nx++;} }
  X[nx]=2; sprintf(nm[nx],"2"); nx++; X[nx]=-2; sprintf(nm[nx],"-2"); nx++;
  int np=0; static double E[4000],L[4000],S[4000],l1[4000]; static int I[4000],J[4000];
  for(int i=0;i<nx;i++)for(int j=0;j<nx;j++) if(X[i]-X[j]>1e-9){ I[np]=i;J[np]=j;E[np]=X[i];l1[np]=X[i]-X[j];np++; }
  #pragma omp parallel for schedule(dynamic)
  for(int k=0;k<np;k++){ double x=X[I[k]],y=X[J[k]]; double a=1,b=0; double c=0.3,d=0.9; long B=3000000; long nb=N/B; double s=0,s2=0;
    for(long t=0;t<nb;t++){ double l=0; for(long n=t*B+1;n<=(t+1)*B;n++){ double e=sf[n]?y:x; double u=e*a-b,v=e*c-d; b=a;a=u;d=c;c=v; if((n&15)==0){double m=fabs(a)+fabs(b); l+=log(m); a/=m;b/=m;c/=m;d/=m;} } l/=B; s+=l;s2+=l*l; }
    L[k]=s/nb; S[k]=sqrt(fmax(s2/nb-L[k]*L[k],0)/nb); }
  /* print the 25 pairs with the smallest slope, and the smallest slope in units of its standard error */
  double mz=1e9; int mk=0; for(int k=0;k<np;k++){ double z=L[k]/(S[k]+1e-300); if(z<mz){mz=z;mk=k;} }
  printf("%d pairs (E,lambda), lambda>0; smallest L/se = %.1f at E=%s, E-lambda=%s\n",np,mz,nm[I[mk]],nm[J[mk]]);
  for(int r=0;r<25;r++){ int b=-1; for(int k=0;k<np;k++) if(L[k]<1e8&&(b<0||L[k]<L[b])) b=k; printf("E=%-14s E-lambda=%-14s lambda=%.4f  slope=%.6f  se=%.1e  slope/lambda^2=%.4f\n",nm[I[b]],nm[J[b]],l1[b],L[b],S[b],L[b]/l1[b]/l1[b]); L[b]=1e9; }
  return 0; }
