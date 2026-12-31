#include <stdio.h>
#include <stdlib.h>
#include <math.h>


static double gauss(void){ double a=(rand()+1.0)/(RAND_MAX+2.0), b=(rand()+1.0)/(RAND_MAX+2.0); return sqrt(-log(a))*cos(2*M_PI*b); }
int main(void){ int NMAX=64; double M=4,kap=1,al=.5;
  for(int smp=0;smp<4;smp++){ srand(1000+smp); double Q[129];
    for(int j=0;j<=NMAX;j++) for(int sg=0;sg<2;sg++){ double x=gauss(),y=gauss(); int n=sg?-j:j; double t=log(fmax(1,j)); Q[n+NMAX]=exp(-(M*t+kap*(pow(1+t,1+al)-1)/(1+al)))*(x*x+y*y); }
    printf("smp %d: ",smp); for(int n=-4;n<=4;n++) printf(" I_%d/A=%.4g",n,Q[n+NMAX]); printf("\n");
    // all sextic resonances a1+a2+a3=b1+b2+b3, squares equal, sets disjoint, |n|<=8 ; print those with largest size*|Psi|/|delta|
    int B=8; double best[12]; int bi[12][6]; double bd[12],bs[12]; for(int i=0;i<12;i++) best[i]=0;
    for(int a=-B;a<=B;a++)for(int b=a;b<=B;b++)for(int c=b;c<=B;c++)for(int d=-B;d<=B;d++)for(int e=d;e<=B;e++){ int f=a+b+c-d-e; if(f<e||f>B) continue;
      if(a*a+b*b+c*c!=d*d+e*e+f*f) continue; if(a==d&&b==e&&c==f) continue; if(a==d||a==e||a==f||b==d||b==e||b==f||c==d||c==e||c==f) continue; if(a>d) continue;
      double sz=sqrt(Q[a+NMAX]*Q[b+NMAX]*Q[c+NMAX]*Q[d+NMAX]*Q[e+NMAX]*Q[f+NMAX]);
      double del=Q[a+NMAX]+Q[b+NMAX]+Q[c+NMAX]-Q[d+NMAX]-Q[e+NMAX]-Q[f+NMAX];
      #define W(n) exp(M*log(fmax(1,abs(n)))+kap*(pow(1+log(fmax(1,abs(n))),1+al)-1)/(1+al))
      double psi=W(a)+W(b)+W(c)-W(d)-W(e)-W(f); double q=sz*fabs(psi)/fabs(del);
      for(int i=0;i<12;i++) if(q>best[i]){ for(int j=11;j>i;j--){best[j]=best[j-1];bd[j]=bd[j-1];bs[j]=bs[j-1];for(int k=0;k<6;k++)bi[j][k]=bi[j-1][k];} best[i]=q;bd[i]=del;bs[i]=sz*fabs(psi);int v[6]={a,b,c,d,e,f};for(int k=0;k<6;k++)bi[i][k]=v[k];break; } }
    for(int i=0;i<6;i++) if(best[i]>0) printf("    (%d,%d,%d;%d,%d,%d)  size*Psi=%.4g  delta/A=%.4g  size*Psi/delta=%.4g\n",bi[i][0],bi[i][1],bi[i][2],bi[i][3],bi[i][4],bi[i][5],bs[i],bd[i],best[i]);
  } }
