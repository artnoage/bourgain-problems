// independent enumeration: all k with |k|_1 = 6, sum k = sum n k = sum n^2 k = 0, support in [0,87].
// method: n1<=n2<=n3 , m1 free; (m2,m3) from the quadratic equation. Each vector is printed once, with sign fixed by
// the smallest mode of the support having positive coefficient.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 88
static long isq(long x){ long r=(long)floor(sqrt((double)x)); while(r*r>x) r--; while((r+1)*(r+1)<=x) r++; return r; }
int main(){
  long cnt=0;
  for(int a=0;a<N;a++) for(int b=a;b<N;b++) for(int c=b;c<N;c++)
   for(int d=0;d<N;d++){
     long S=a+b+c-d, Q=(long)a*a+(long)b*b+(long)c*c-(long)d*d;
     // e+f=S, e^2+f^2=Q, d<=e<=f
     long D=2*Q-S*S; if(D<0) continue; long r=isq(D); if(r*r!=D) continue;
     if((S-r)%2) continue; long e=(S-r)/2, f=(S+r)/2;
     if(e<d||f>=N||e<0) continue;
     // disjoint
     int n[3]={a,b,c}; long m[3]={d,e,f}; int ok=1;
     for(int i=0;i<3;i++)for(int j=0;j<3;j++) if(n[i]==m[j]) ok=0;
     if(!ok) continue;
     if(a<d){ cnt++; printf("%d %d %d %ld %ld %ld\n",a,b,c,(long)d,e,f);} // a = smallest mode, positive sign
   }
  fprintf(stderr,"count up to sign %ld\n",cnt);
  return 0;
}
