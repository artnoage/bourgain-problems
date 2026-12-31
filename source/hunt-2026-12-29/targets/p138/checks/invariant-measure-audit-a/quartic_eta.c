// Sums over ordered quartic monomials u_a u_b conj(u_c) conj(u_d), a+b=c+d, {a,b}!={c,d}, all |.|<=N:
//   Scanc = sum |<a>^M+<b>^M-<c>^M-<d>^M| / |a^2+b^2-c^2-d^2| * (<a><b><c><d>)^(-M/2)
//   Sabs  = sum (<a>^M+<b>^M+<c>^M+<d>^M) / |a^2+b^2-c^2-d^2| * (<a><b><c><d>)^(-M/2)
// (amplitude A and constants removed). Also splits Scanc into Case 1 / Case 2 of the text (r=4).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
static inline double br(int n){ int a=abs(n); return a<1?1.0:(double)a; }
static int cmp(const void*x,const void*y){double a=*(double*)x,b=*(double*)y;return (a<b)-(a>b);}
int main(int argc,char**argv){
  double M=atof(argv[1]);
  int NN[]={4,8,16,32,64,128,256,512}; int nN=8; if(argc>2) nN=atoi(argv[2]);
  for(int q=0;q<nN;q++){
    int N=NN[q]; int L=2*N+1;
    double *wM=malloc(L*sizeof(double)),*wh=malloc(L*sizeof(double));
    for(int i=0;i<L;i++){ wM[i]=pow(br(i-N),M); wh[i]=pow(br(i-N),-M/2+0.05); }
    double Sc=0,Sa=0,Sc1=0,Sc2=0;
    #pragma omp parallel for reduction(+:Sc,Sa,Sc1,Sc2) schedule(dynamic,4)
    for(int a=-N;a<=N;a++) for(int b=-N;b<=N;b++) for(int c=-N;c<=N;c++){
      int d=a+b-c; if(abs(d)>N) continue;
      if(c==a||c==b) continue;
      double D=fabs(2.0*(a-c)*(double)(a-d));
      double amp=wh[a+N]*wh[b+N]*wh[c+N]*wh[d+N];
      double p=fabs(wM[a+N]-wM[c+N]+wM[b+N]-wM[d+N]);
      double s=wM[a+N]+wM[b+N]+wM[c+N]+wM[d+N];
      double w[4]={br(a),br(b),br(c),br(d)}; qsort(w,4,sizeof(double),cmp);
      Sc+=p/D*amp; Sa+=s/D*amp;
      if(w[2]>sqrt(w[0])/32.0) Sc1+=p/D*amp; else Sc2+=p/D*amp;
    }
    printf("[weights <n>^(-M/2+1/20)] M=%g N=%4d  with cancellation %.10f (case1 %.6f case2 %.6f)   without %.10f\n",M,N,Sc,Sc1,Sc2,Sa); fflush(stdout);
    free(wM);free(wh);
  }
}
