// Sum (15.11) for r=4 (cubic term), all modes |n|<=N, scaled by A:
//   S  = sum over (a,b,c,d), a+b=c+d, index k!=0, D=a^2+b^2-c^2-d^2 !=0 of |W(a)+W(b)-W(c)-W(d)|/|D| * prod W^{-1/2}
//   S' = the same with W(a)+W(b)+W(c)+W(d) in place of |W(a)+W(b)-W(c)-W(d)| (no cancellation used)
// W(n)=<n>^M (kind 0) or exp(M((1+t)^1.5-1)/1.5), t=log<n> (kind 1). The factor A^{4/2}/A=A is left out.
// S should converge for N->infinity, S' should grow like log N.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc,char**argv){
  double M=atof(argv[1]);int kind=atoi(argv[2]);
  int Ns[]={8,16,32,64,128,256,512};
  for(int q=0;q<7;q++){
    int N=Ns[q];double*l=malloc(sizeof(double)*(2*N+1));
    for(int n=-N;n<=N;n++){double t=log(abs(n)<1?1:abs(n));l[n+N]=kind?M*(pow(1+t,1.5)-1)/1.5:M*t;}
    double S=0,Sp=0,mx=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:S,Sp) reduction(max:mx)
    for(int a=-N;a<=N;a++)for(int b=a;b<=N;b++)for(int c=-N;c<=N;c++){
      int d=a+b-c;if(d<-N||d>N||d<c)continue;
      if((a==c&&b==d))continue;
      long D=(long)a*a+(long)b*b-(long)c*c-(long)d*d;if(D==0)continue;
      double h=0.5*(l[a+N]+l[b+N]+l[c+N]+l[d+N]);
      if(h-fmax(fmax(l[a+N],l[b+N]),fmax(l[c+N],l[d+N]))>60)continue;
      double ea=exp(l[a+N]-h),eb=exp(l[b+N]-h),ec=exp(l[c+N]-h),ed=exp(l[d+N]-h);
      double mult=(a==b?1:2)*(c==d?1:2);
      double r=fabs(ea+eb-ec-ed)/labs(D),rp=(ea+eb+ec+ed)/labs(D);
      S+=mult*r;Sp+=mult*rp;if(r>mx)mx=r;
    }
    printf("M=%g kind=%d N=%4d  S=%.6f  S'=%.6f  largest term of S %.4f\n",M,kind,N,S,Sp,mx);fflush(stdout);
    free(l);
  }
}
