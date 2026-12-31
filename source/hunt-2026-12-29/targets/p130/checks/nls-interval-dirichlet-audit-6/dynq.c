/* Truncated Hamiltonian system for the Dirichlet problem (AUDIT-NLS-INTERVAL-DIRICHLET-6.md, Section 5).
   i q_j' = j^2 q_j + [f(|u|^2)u]_j, 1<=j<=K, u = sqrt2 sum q_j sin jx, f(y) = b y + f2 y^2.
   The projection onto the modes <= K is computed exactly (quadrature with 2G > 6K points on the circle).
   Splitting ABA(8,4) between the linear part (exact) and the projected nonlinear part (RK4, error negligible).
   usage: dyn K b f2 T dt out_every  I1 phi1 I2 phi2 ... IK phiK
   prints: time, window averages (over 2 pi) of I_j = |q_j|^2.                                         */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define KM 40
#define GM 160
static int K,G; static double S[GM][KM]; static double b,f2;
static void nl(const double*restrict qr,const double*restrict qi,double*restrict pr,double*restrict pi){
  double ar[KM],ai[KM]; for(int j=0;j<K;j++){ar[j]=0;ai[j]=0;}
  for(int k=0;k<G-1;k++){ double ur=0,ui=0; const double*s=S[k];
    for(int j=0;j<K;j++){ur+=s[j]*qr[j];ui+=s[j]*qi[j];}
    double y=2*(ur*ur+ui*ui); double f=y*(b+f2*y); ur*=f; ui*=f;
    for(int j=0;j<K;j++){ar[j]+=s[j]*ur;ai[j]+=s[j]*ui;} }
  double c=2.0/G; for(int j=0;j<K;j++){pr[j]=c*ar[j];pi[j]=c*ai[j];}
}
static void nlflow(double*qr,double*qi,double h){ /* q' = -i P(q): qr' = Pi, qi' = -Pr */
  double kr[4][KM],ki[4][KM],tr[KM],ti[KM],pr[KM],pi[KM];
  static const double c[4]={0,0.5,0.5,1.0};
  for(int s=0;s<4;s++){ for(int j=0;j<K;j++){ tr[j]=qr[j]+(s?h*c[s]*kr[s-1][j]:0); ti[j]=qi[j]+(s?h*c[s]*ki[s-1][j]:0);}
    nl(tr,ti,pr,pi); for(int j=0;j<K;j++){kr[s][j]=pi[j];ki[s][j]=-pr[j];} }
  for(int j=0;j<K;j++){ qr[j]+=h/6*(kr[0][j]+2*kr[1][j]+2*kr[2][j]+kr[3][j]); qi[j]+=h/6*(ki[0][j]+2*ki[1][j]+2*ki[2][j]+ki[3][j]); }
}
static double energy(const double*qr,const double*qi,double*mass){ double e=0,m=0; for(int j=0;j<K;j++){double I=qr[j]*qr[j]+qi[j]*qi[j]; e+=(j+1.)*(j+1.)*I; m+=I;}
  double p=0; for(int k=0;k<G-1;k++){double ur=0,ui=0; for(int j=0;j<K;j++){ur+=S[k][j]*qr[j];ui+=S[k][j]*qi[j];} double y=2*(ur*ur+ui*ui); p+=b*y*y/2+f2*y*y*y/3;}
  *mass=m; return e+p/G; }
int main(int argc,char**argv){
  K=atoi(argv[1]); b=atof(argv[2]); f2=atof(argv[3]); double T=atof(argv[4]),dt0=atof(argv[5]); int every=atoi(argv[6]);
  G=3*K+2; double qr[KM],qi[KM];
  for(int k=0;k<G-1;k++)for(int j=0;j<K;j++)S[k][j]=sin(M_PI*(k+1.)*(j+1.)/G);
  for(int j=0;j<K;j++){double I=atof(argv[7+2*j]),ph=atof(argv[8+2*j]); qr[j]=sqrt(I)*cos(ph); qi[j]=-sqrt(I)*sin(ph);}
  /* one window = 2 pi = ns steps */
  int ns=(int)ceil(2*M_PI/dt0); double dt=2*M_PI/ns;
  static const double a[8]={0.0711334264982231177779387300061549964174,0.241153427956640098736487795326289649618,0.521411761772814789212136078067994229991,-0.333698616227678005726562603400438876027,-0.333698616227678005726562603400438876027,0.521411761772814789212136078067994229991,0.241153427956640098736487795326289649618,0.0711334264982231177779387300061549964174};
  static const double be[7]={0.183083687472197221961703757166430291072,0.310782859898574869507522291054262796375,-0.0265646185119588006972121379164987592663,0.0653961422823734184559721793911134363710,-0.0265646185119588006972121379164987592663,0.310782859898574869507522291054262796375,0.183083687472197221961703757166430291072};
  double cr[8][KM],ci[8][KM]; for(int s=0;s<8;s++)for(int j=0;j<K;j++){double w=(j+1.)*(j+1.)*a[s]*dt; cr[s][j]=cos(w);ci[s][j]=-sin(w);}
  long nw=(long)(T/(2*M_PI)); double m0,m1,e0=energy(qr,qi,&m0),e1; double rawmax[KM],rawmin[KM],I0[KM]; for(int j=0;j<K;j++){I0[j]=qr[j]*qr[j]+qi[j]*qi[j];rawmax[j]=rawmin[j]=I0[j];}
  for(long w=0;w<nw;w++){ double av[KM]; memset(av,0,sizeof av);
    for(int st=0;st<ns;st++){
      for(int s=0;s<8;s++){ for(int j=0;j<K;j++){double r=qr[j]*cr[s][j]-qi[j]*ci[s][j]; qi[j]=qr[j]*ci[s][j]+qi[j]*cr[s][j]; qr[j]=r;} if(s<7)nlflow(qr,qi,be[s]*dt); }
      for(int j=0;j<K;j++){double I=qr[j]*qr[j]+qi[j]*qi[j]; av[j]+=I; if(I>rawmax[j])rawmax[j]=I; if(I<rawmin[j])rawmin[j]=I;}
    }
    if(w%every==0){ printf("Q %.10g",2*M_PI*(w+1)); for(int j=0;j<K;j++)printf(" %.10e %.10e",qr[j],qi[j]); printf("\n"); }
  }
  e1=energy(qr,qi,&m1); printf("E %.3e M %.3e dt %.5f\n",(e1-e0)/e0,(m1-m0)/m0,dt);
  printf("RAWMAX"); for(int j=0;j<K;j++)printf(" %.5e",rawmax[j]/I0[j]-1); printf("\nRAWMIN"); for(int j=0;j<K;j++)printf(" %.5e",rawmin[j]/I0[j]-1); printf("\n");
  return 0;
}
