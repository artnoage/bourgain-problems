/* compile: gcc -O3 -march=native -ffast-math -fopenmp -o chain3 chain3.c -lm */
/* chain3: as chain.c, but every sample starts at the EDGE of the excluded zone: a random l from the monomials of P on a random bond gets
   |l.(V+v)| = nu (1+u), u in [0,1], nu = eps^{(1-kappa)/2}, kappa = 1/4 (rescaled: xi ~ 1, e = eps), all other divisors of P are >= nu.
   T = two periods of the slow angle.  Printed: max |J_j(t)-J_j(0)|/nu; (3.23) claims <= 1 for small eps, first order theory predicts C eps^{kappa}.
   usage: chain3 n eps dt samples bmode vmode seed gauge
   Break attempts by simulation.  Rescaled chain (q = A^{1/2} Q, time A t):
     i dQ_j/dt = v_j Q_j + b_j |Q_j|^2 Q_j + eps dP/dQbar_j,   eps = A^{r-1} = A (r=2),
   P = sum over bonds of real polynomials of degree 6 with random coefficients in [-1,1] (resonant and non resonant monomials).
   Strang splitting: exact rotation for the integrable part, RK4 for the P-flow (eps dt small).
   For every sample: J_j(0) uniform in [1,2], random angles.  Output: distribution of max_{t,j} |J_j(t)-J_j(0)|, and the
   number of samples for which some relative phase l.theta (|l|<=6 on a bond) is locked (mean frequency 0).
   usage: chain n eps T dt samples bmode vmode seed gauge
     bmode 0: b=1; 1: b=(-1)^j;  vmode 0: V=0; 1: V_j=-1.5 b_j (frequencies around 0); 2: V_j = 0.37 for all j
     gauge 1: only gauge invariant monomials  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex C;
#define MAXN 16
static int n; static double b[MAXN], V[MAXN];
typedef struct {int a,ap,c,cp; double g;} Mono;
static Mono M[MAXN][400]; static int nM[MAXN];
static double urand(unsigned long long *s){ *s ^= *s<<13; *s ^= *s>>7; *s ^= *s<<17; return (*s>>11)*(1.0/9007199254740992.0);}
static void dP(const C*Q, C*G){
  C pw[MAXN][8], pc[MAXN][8];
  for(int j=0;j<n;j++){ pw[j][0]=1; pc[j][0]=1; for(int k=1;k<8;k++){pw[j][k]=pw[j][k-1]*Q[j]; pc[j][k]=conj(pw[j][k]);} G[j]=0; }
  for(int j=0;j+1<n;j++){ int k=j+1;
    for(int m=0;m<nM[j];m++){ Mono*p=&M[j][m]; double g=p->g;
      /* g ( q^a qb^ap r^c rb^cp + cc ) */
      C A1=pw[j][p->a]*pc[j][p->ap], B1=pw[k][p->c]*pc[k][p->cp];
      C A2=conj(A1), B2=conj(B1);
      if(p->ap) G[j]+=g*p->ap*pw[j][p->a]*pc[j][p->ap-1]*B1;
      if(p->a)  G[j]+=g*p->a *pc[j][p->a-1]*pw[j][p->ap]*B2;
      if(p->cp) G[k]+=g*p->cp*A1*pw[k][p->c]*pc[k][p->cp-1];
      if(p->c)  G[k]+=g*p->c *A2*pc[k][p->c-1]*pw[k][p->cp];
    } }
}
int main(int argc,char**argv){
  n=atoi(argv[1]); double eps=atof(argv[2]), dt=atof(argv[3]); int S=atoi(argv[4]); double nu=pow(eps,0.375), T=2*2*M_PI/nu;
  int bmode=atoi(argv[5]), vmode=atoi(argv[6]); unsigned long long seed=atoll(argv[7]); int gauge=atoi(argv[8]);
  unsigned long long s0=88172645463325252ULL+seed*7919; for(int i=0;i<20;i++)urand(&s0);
  for(int j=0;j<n;j++){ b[j]=bmode? ((j&1)?-1.0:1.0):1.0; V[j]= vmode==1? -1.5*b[j] : (vmode==2?0.37:0.0); }
  int tot=0;
  for(int j=0;j+1<n;j++){ nM[j]=0;
    for(int a=0;a<=6;a++)for(int ap=0;a+ap<=6;ap++)for(int c=0;a+ap+c<=6;c++){ int cp=6-a-ap-c;
      int l1=a-ap,l2=c-cp; if(l1==0||l2==0) continue; if(l1<0) continue; /* one of each conjugate pair */
      if(gauge && l1+l2!=0) continue;
      M[j][nM[j]].a=a;M[j][nM[j]].ap=ap;M[j][nM[j]].c=c;M[j][nM[j]].cp=cp;M[j][nM[j]].g=2*urand(&s0)-1; nM[j]++; }
    tot+=nM[j]; }
  long N=(long)(T/dt);
  double *dev=malloc(sizeof(double)*S); int *lock=calloc(S,sizeof(int)); int *bad=calloc(S,sizeof(int));
  double *mind=malloc(sizeof(double)*S);
  #pragma omp parallel for schedule(dynamic,4)
  for(int q=0;q<S;q++){
    unsigned long long s=1234567ULL+(unsigned long long)(q+1)*2654435761ULL+seed*104729ULL; for(int i=0;i<30;i++)urand(&s);
    C Q[MAXN],k1[MAXN],k2[MAXN],k3[MAXN],k4[MAXN],X[MAXN]; double J0[MAXN],ph[MAXN],md=0;
    double dm=0; int tries=0;
    for(;;){ tries++;
      for(int j=0;j<n;j++) J0[j]=1+urand(&s);
      int jb=(int)(urand(&s)*(n-1)); int m=(int)(urand(&s)*nM[jb]); int l1=M[jb][m].a-M[jb][m].ap,l2=M[jb][m].c-M[jb][m].cp;
      double target=nu*(1+urand(&s)); if(urand(&s)<0.5)target=-target;
      /* solve l1 (V+b J0)+l2 (V'+b' J1) = target for J1 */
      double J1=((target-l1*(V[jb]+b[jb]*J0[jb]))/l2-V[jb+1])/b[jb+1];
      if(J1<1||J1>2) { if(tries>100000){dm=-1;break;} continue; }
      J0[jb+1]=J1; dm=1e9;
      for(int j=0;j+1<n;j++)for(int mm=0;mm<nM[j];mm++){ int a1=M[j][mm].a-M[j][mm].ap,a2=M[j][mm].c-M[j][mm].cp;
        double w=fabs(a1*(V[j]+b[j]*J0[j])+a2*(V[j+1]+b[j+1]*J0[j+1])); if(w<dm)dm=w; }
      if(dm>=nu*(1-1e-9)) break; }
    for(int j=0;j<n;j++){ double th=2*M_PI*urand(&s); Q[j]=sqrt(J0[j])*cexp(-I*th); ph[j]=0; }
    mind[q]=dm;
    C Qold[MAXN]; memcpy(Qold,Q,sizeof(Q));
    double h=eps*dt;
    #define ROT(tt) for(int j=0;j<n;j++){ double a_=creal(Q[j])*creal(Q[j])+cimag(Q[j])*cimag(Q[j]); double w=V[j]+b[j]*a_; Q[j]*=cexp(-I*w*(tt)); ph[j]+=w*(tt); }
    ROT(dt/2)
    for(long it=0;it<N;it++){
      C Qb[MAXN]; memcpy(Qb,Q,sizeof(Q));
      dP(Q,k1); for(int j=0;j<n;j++){k1[j]*=-I; X[j]=Q[j]+0.5*h*k1[j];}
      dP(X,k2); for(int j=0;j<n;j++){k2[j]*=-I; X[j]=Q[j]+0.5*h*k2[j];}
      dP(X,k3); for(int j=0;j<n;j++){k3[j]*=-I; X[j]=Q[j]+h*k3[j];}
      dP(X,k4); for(int j=0;j<n;j++){k4[j]*=-I; Q[j]+=h/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]);}
      double big=0;
      for(int j=0;j<n;j++){ ph[j]-=carg(Q[j]*conj(Qb[j])); double J=creal(Q[j])*creal(Q[j])+cimag(Q[j])*cimag(Q[j]); double d=fabs(J-J0[j]); if(d>md)md=d; if(J>big)big=J; }
      if(!(big<50)){ bad[q]=1; md=1e9; break; }
      ROT(dt)
    }
    dev[q]=md;
    /* locked phases: |l.ph|/T small although not zero for rotation */
    for(int j=0;j+1<n && !bad[q];j++)for(int m=0;m<nM[j];m++){ int l1=M[j][m].a-M[j][m].ap,l2=M[j][m].c-M[j][m].cp;
       if(fabs(l1*ph[j]+l2*ph[j+1])<2*M_PI*1.5) {lock[q]=1;} }
  }
  int nl=0,nb=0,c=0; double mx=0,sum=0; for(int q=0;q<S;q++){nl+=lock[q];nb+=bad[q]; if(mind[q]>0&&!bad[q]){c++; sum+=dev[q]; if(dev[q]>mx)mx=dev[q];}}
  printf("n=%d eps=%g nu=%.3g T=%.3g S=%d b:%s V:%s monomials=%d | escaped %d | max dev/nu = %.4g  mean dev/nu = %.4g | max dev*nu/eps = %.4g\n",n,eps,nu,T,S,bmode?"alternating":"1",vmode==1?"-1.5b":(vmode==2?"0.37":"0"),tot,nb,mx/nu,sum/c/nu,mx*nu/eps);
  return 0;
}
