// Lemma 3.6, generating function F_(1) of f(y)=y: sup_n <n>^{M'/2+1} sum_{a+b=c+n, {a,b}!={c,n}} <a>^{-M'/2}<b>^{-M'/2}<c>^{-M'/2} / (2|a-n||b-n|), M'=8
// must be bounded uniformly in N (coefficients of absolute value <= const/|D|).
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <initializer_list>
int main(){ for(int N: {25,50,100,200,400,800}){ double best=0; int bn=0; double* w=new double[2*N+1]; for(int a=-N;a<=N;a++){double x=abs(a)<1?1:abs(a); w[a+N]=1/(x*x*x*x);} 
 for(int n=0;n<=N;n++){ double s=0; for(int a=-N;a<=N;a++) if(a!=n) for(int b=-N;b<=N;b++) if(b!=n){ int c=a+b-n; if(c<-N||c>N)continue; s+=w[a+N]*w[b+N]*w[c+N]/(2.0*abs(a-n)*abs(b-n)); } double x=n<1?1:n; double v=s*x*x*x*x*x; if(v>best){best=v;bn=n;} if(n==N) printf("N=%d value at n=N: %.4f  ",N,v);} printf("sup over n: %.4f at n=%d\n",best,bn); delete[] w; } }
