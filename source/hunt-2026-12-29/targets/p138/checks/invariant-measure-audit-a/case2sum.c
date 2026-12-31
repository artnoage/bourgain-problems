// Quartic sum restricted to Case 2 (r=4): the two smaller letters x,y with max(<x>,<y>) <= w1^(1/2)/32; w1 up to N.
// Exact differences of M-th powers via long double / __float128 where needed.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <quadmath.h>
typedef __float128 Q;
static Q pw(Q x,int M){Q r=1;for(int i=0;i<M;i++)r*=x;return r;}
static long br(long n){long a=labs(n);return a<1?1:a;}
int main(int argc,char**argv){
  int M=atoi(argv[1]); long Nmax=atol(argv[2]);
  double Sc=0,Sa=0; long next=2048;
  for(long w1=1024;w1<=Nmax;w1++){
    long lim=(long)floor(sqrt((double)w1)/32.0); while(1024*lim*lim>w1)lim--; 
    for(int sg=-1;sg<=1;sg+=2){ long n1=sg*w1;
      for(long x=-lim;x<=lim;x++)for(long y=-lim;y<=lim;y++){
        // signs: n1 has +; choices of (sign n2, sign x, sign y) with two + and two -
        int S[3][3]={{-1,-1,1},{-1,1,-1},{1,-1,-1}};
        for(int k=0;k<3;k++){
          int e2=S[k][0],ex=S[k][1],ey=S[k][2];
          long n2=-e2*(n1+ex*x+ey*y);
          if(labs(n2)>w1) continue;            // n1 is a largest letter
          if(e2==-1 && n2==n1) continue;       // cancelled
          if(ex==-ey && x==y) continue;
          long D=n1*n1+e2*n2*n2+ex*x*x+ey*y*y; if(D==0){printf("D=0!\n");continue;}
          Q P=pw(w1,M)+e2*pw(br(n2),M)+ex*pw(br(x),M)+ey*pw(br(y),M); if(P<0)P=-P;
          Q T=pw(w1,M)+pw(br(n2),M)+pw(br(x),M)+pw(br(y),M);
          double amp=pow((double)w1*(double)br(n2)*(double)br(x)*(double)br(y),-0.5*M);
          Sc+=(double)(P/labs(D))*amp; Sa+=(double)(T/labs(D))*amp;
        }
      }
    }
    if(w1==next){ printf("M=%d N=%8ld case2: with cancellation %.8f  without %.8f\n",M,w1,Sc,Sa); fflush(stdout); next*=2; }
  }
}
