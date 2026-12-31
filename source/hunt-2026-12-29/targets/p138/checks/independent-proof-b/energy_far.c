/* Step i=-1, energy sum of Lemma 9.2 in absolute values:
   S_N  = sum_{k=e_a+e_b-e_c-e_d, a+b=c+d, {a,b}!={c,d}} |1/a_a+1/a_b-1/a_c-1/a_d| y_a y_b y_c y_d / |k.n^2| ,
   S'_N = the same with max(1/a) instead of the alternating sum (no cancellation),
   y_n^2 = lam_n a_n.  theta=1/2 is used, because for theta=1/100 the tails cannot be seen for reachable N.
   Evidence only: S_N must stay bounded in N, S'_N need not. */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
int main(int argc,char**argv){
  double th=atof(argv[1]), l0=atof(argv[2]);
  int Ns[]={8,16,32,64,128,256,512};
  for(int q=0;q<7;q++){
    int N=Ns[q]; double S=0,S1=0,Sact=0;
    double *y=malloc((2*N+1)*sizeof(double)),*g=malloc((2*N+1)*sizeof(double));
    for(int n=-N;n<=N;n++){double l=l0+pow(abs(n),th); y[n+N]=sqrt(l)*exp(-l); g[n+N]=exp(2*l);}
    for(int a=-N;a<=N;a++)for(int b=a;b<=N;b++)for(int c=-N;c<=N;c++){
      int d=a+b-c; if(d<c||d>N||d<-N)continue; if(c==a||c==b)continue;
      double kn=2.0*fabs((double)(c-a)*(double)(c-b));
      double Y=y[a+N]*y[b+N]*y[c+N]*y[d+N]/kn;
      double al=fabs(g[a+N]+g[b+N]-g[c+N]-g[d+N]);
      double mx=fmax(fmax(g[a+N],g[b+N]),fmax(g[c+N],g[d+N]));
      S+=al*Y; S1+=mx*Y;
    }
    printf("theta=%.2f lam0=%.1f N=%4d  S_N=%.6e  (without cancellation %.6e)  S_N e^{2 lam0}=%.4f\n",th,l0,N,S,S1,S*exp(2*l0)); fflush(stdout);
    free(y);free(g);
  }
  return 0;}
