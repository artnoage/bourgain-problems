/* Break attempt for "growth of l_n for every energy  =>  L(E)>0":
   random concatenation of the words (v) and (0,-v,0) with probability 1/2 each, energy E=0.
   At E=0: A(v)^{-1} = A(0)A(-v)A(0), so M = A(v)^{S}, S = simple random walk: L(0)=0 but l_n(0) ~ c sqrt(n).
   Computes E log||M|| at E=0 after m words, slopes L(E) near 0, and the density of states near 0 (Sturm counts). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s0=88172645463325252ULL; static inline uint64_t rn(){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return s0;}
static double v=3.0;
static inline void step(double a[4],double e){double x=e*a[0]-a[2],y=e*a[1]-a[3];a[2]=a[0];a[3]=a[1];a[0]=x;a[1]=y;}
int main(){
  printf("v=%g\n",v);
  /* exact at E=0: M = +-A(v)^S with the integer walk S (the floating point product is dominated by rounding for m > 2^9: it behaves like L(1e-16)) */
  double tr=v,ev=(tr+sqrt(tr*tr-4))/2;
  for(int k=4;k<=20;k+=2){ long m=1L<<k; int R=k<=12?20000:2000; double s=0,sf=0; int Rf=k<=14?400:40;
    for(int r=0;r<R;r++){ long S=0; double a[4]={1,0,0,1},l=0; int fl=r<Rf;
      for(long i=0;i<m;i++){ int b=(rn()>>20)&1; S+=b?-1:1; if(fl){ if(b) step(a,-v); else {step(a,0);step(a,v);step(a,0);} if((i&7)==7){double n=fabs(a[0])+fabs(a[1])+fabs(a[2])+fabs(a[3]);l+=log(n);for(int j=0;j<4;j++)a[j]/=n;} } }
      /* ||A(v)^S||: A(v) = P diag(ev,1/ev) P^-1; entries by Chebyshev: A^S = U_{S-1} A - U_{S-2}; norm from Frobenius norm f: ||.||=(sqrt(f^2+2)+sqrt(f^2-2))/2 */
      long q=labs(S); double L=q*log(ev), U1=(1-exp(-2*L))/(ev-1/ev)*ev/ev, x2=exp(-2*L); /* scaled by exp(-L) */
      double u1=(1-x2)/(ev-1/ev), u2=(1/ev-ev*x2)/(ev-1/ev); (void)U1;
      double A00=tr*u1-u2, A01=-u1, A10=u1, A11=-u2; double f=sqrt(A00*A00+A01*A01+A10*A10+A11*A11);
      double e2=exp(-2*L); double nn=(sqrt(f*f+2*e2)+sqrt(fmax(f*f-2*e2,0)))/2; s+=L+log(nn);
      if(fl){double n=sqrt(a[0]*a[0]+a[1]*a[1]+a[2]*a[2]+a[3]*a[3]); sf+=l+log(n);} }
    printf("E=0, words m=2^%2d: exact E log||M||=%9.3f  /sqrt(m)=%.4f (limit %.4f)   floating point product: %.3f\n",k,s/R,s/R/sqrt((double)m),log(ev)*sqrt(2/M_PI),sf/Rf); }
  for(int k=0;k<=12;k++){ double E=k==0?0.5:pow(10,-k*1.0)*1.0; long m=40000000; double a[4]={1,0,0,1},l=0; long len=0; 
    /* Sturm count for the density of states in [-E,E] simultaneously */
    double d1=1,d2=1; long c1=0,c2=0;
    for(long i=0;i<m;i++){ double w[3]; int L; if((rn()>>20)&1){w[0]=v;L=1;} else {w[0]=0;w[1]=-v;w[2]=0;L=3;}
      for(int j=0;j<L;j++){ step(a,E-w[j]); d1=(E-w[j])-1/d1; if(d1==0)d1=1e-300; c1+=d1>0; d2=(-E-w[j])-1/d2; if(d2==0)d2=1e-300; c2+=d2>0; }
      len+=L; if((i&7)==7){double n=fabs(a[0])+fabs(a[1])+fabs(a[2])+fabs(a[3]);l+=log(n);for(int j=0;j<4;j++)a[j]/=n;} }
    double lam=l/len, dk=(double)(c1-c2)/len, lg=log(1/E);
    printf("E=%8.1e  L(E)=%.5f  L*log(1/E)=%.4f   k([-E,E])=%.6f  k*log^2(1/E)=%.4f\n",E,lam,lam*lg,dk,dk*lg*lg); }
  return 0; }
