// r=6: sum over ordered tuples (a1,a2,a3;b1,b2,b3), a1+a2+a3=b1+b2+b3, k!=0, D!=0, all |.|<=N, of
//   |Psi|/|D| * prod <.>^(-M/2)          (with the signed weights: "with cancellation")
//   sum of absolute weights /|D| * prod  ("without")
// Conjugate pairs a_i=b_j are allowed as long as k!=0 (then r-2 letters remain). Up to 256 sign patterns / orderings:
// only the pattern +++--- is summed; other orderings give a constant factor.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
int main(int argc,char**argv){
  double M=atof(argv[1]); int Nmax=atoi(argv[2]);
  for(int N=4;N<=Nmax;N*=2){
    int L=2*N+1; double*wM=malloc(L*sizeof(double)),*wh=malloc(L*sizeof(double));
    for(int i=0;i<L;i++){double b=fmax(1,abs(i-N));wM[i]=pow(b,M);wh[i]=pow(b,-M/2);}
    double Sc=0,Sa=0,Sc4=0,Sa4=0;
    #pragma omp parallel for reduction(+:Sc,Sa,Sc4,Sa4) schedule(dynamic,1)
    for(int a1=-N;a1<=N;a1++)for(int a2=a1;a2<=N;a2++)for(int a3=a2;a3<=N;a3++){
      int S=a1+a2+a3; long Q=(long)a1*a1+(long)a2*a2+(long)a3*a3;
      double ma=(a1==a2&&a2==a3)?1:((a1==a2||a2==a3)?3:6);
      double pa=ma*wh[a1+N]*wh[a2+N]*wh[a3+N], wa=wM[a1+N]+wM[a2+N]+wM[a3+N];
      for(int b1=-N;b1<=N;b1++)for(int b2=b1;b2<=N;b2++){
        int b3=S-b1-b2; if(b3<b2)break; if(b3>N)continue;
        long D=Q-(long)b1*b1-(long)b2*b2-(long)b3*b3; if(D==0)continue;
        double mb=(b1==b2&&b2==b3)?1:((b1==b2||b2==b3)?3:6);
        double wb=wM[b1+N]+wM[b2+N]+wM[b3+N];
        double amp=pa*mb*wh[b1+N]*wh[b2+N]*wh[b3+N]/fabs((double)D);
        // signed sum: cancel equal letters exactly to avoid roundoff
        double p=0; int ua[3]={a1,a2,a3},ub[3]={b1,b2,b3},fa[3]={1,1,1},fb[3]={1,1,1};
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(fa[i]&&fb[j]&&ua[i]==ub[j]){fa[i]=fb[j]=0;}
        double pw=0,mw=0; for(int i=0;i<3;i++){if(fa[i])pw+=wM[ua[i]+N];if(fb[i])mw+=wM[ub[i]+N];}
        p=fabs(pw-mw);
        Sc+=p*amp; Sa+=(pw+mw)*amp;
        int red=fa[0]+fa[1]+fa[2]; if(red==2){Sc4+=p*amp;Sa4+=(pw+mw)*amp;}
      }
    }
    printf("r=6 M=%g N=%3d with cancellation %.6e (of which with a cancelled pair %.6e)  without %.6e (%.6e)\n",M,N,Sc,Sc4,Sa,Sa4);fflush(stdout);
    free(wM);free(wh);
  }
}
