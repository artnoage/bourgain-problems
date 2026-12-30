// Lemma 16: E X_n((a,b]) - n(N(b)-N(a)) and P(X_n != X1+X2). N(b)-N(a) from a long run with the same energies.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
int main(int c,char**v){
  double la=atof(v[1]),a=atof(v[2]),d=atof(v[3]); int n=atoi(v[4]); long S=atol(v[5]); double b=a+d; int q=n/2;
  double sx=0,sx2=0,sne=0,sdn=0,sxx=0; long nlong=0;
  #pragma omp parallel reduction(+:sx,sx2,sne,sdn,sxx,nlong)
  { int id=omp_get_thread_num(); uint64_t s0=0x9E3779B97F4A7C15ULL*(id+3)^98765,s1=0xD1B54A32D192ED03ULL*(id+11); uint64_t w=0; int left=0;
    double la_=1.7,lb_=1.7001; // stationary long run, for N(b)-N(a)
    #pragma omp for
    for(long s=0;s<S;s++){
      double ra=INFINITY,rb=INFINITY,pa=INFINITY,pb=INFINITY; int ca=0,cb=0,c1a=0,c1b=0,c2a=0,c2b=0;
      for(int j=0;j<n;j++){ if(!left){ uint64_t A=s0,B=s1; w=rotl(A+B,24)+A; B^=A; s0=rotl(A,24)^B^(B<<16); s1=rotl(B,37); left=64;} double V=(w&1)?la:-la; w>>=1; left--;
        ra=a-V-1/ra; rb=b-V-1/rb; if(ra==0)ra=1e-300; if(rb==0)rb=1e-300; ca+=ra<0; cb+=rb<0;
        if(j==q){pa=INFINITY;pb=INFINITY; }
        pa=a-V-1/pa; pb=b-V-1/pb; if(pa==0)pa=1e-300; if(pb==0)pb=1e-300;
        if(j<q){c1a+=pa<0;c1b+=pb<0;} else {c2a+=pa<0;c2b+=pb<0;}
        la_=a-V-1/la_; lb_=b-V-1/lb_; if(la_==0)la_=1e-300; if(lb_==0)lb_=1e-300; sdn+=(la_<0)-(lb_<0); nlong++;
      }
      int X=ca-cb,Y=(c1a-c1b)+(c2a-c2b); sx+=X; sx2+=(double)X*X; sne+=(X!=Y); sxx+=X>=2;
    }
  }
  double m=sx/S,se=sqrt((sx2/S-m*m)/S),dN=sdn/nlong;
  printf("la=%g a=%g d=%.2e n=%d: E X_n=%.5f +- %.5f, n*(N(b)-N(a))=%.5f, diff=%.5f ; P(X != X1+X2)=%.5f ; P(X>=2)=%.5f, Poisson value %.5f\n",la,a,d,n,m,se,n*dN,m-n*dN,sne/S,sxx/S,1-exp(-n*dN)*(1+n*dN));
}
