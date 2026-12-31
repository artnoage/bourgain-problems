/* Resonant six-wave model for i u_t + u_xx - f(|u|^2)u = 0 on the circle, f(y) = y + f2 y^2.
 *
 * Scaled variables u = A^{1/2} w, time in units 1/A, eps = f2*A.  Only the resonant terms are kept:
 *    H4 = -(1/2) sum |w_j|^4                       (resonant quartic part; the term ||w||^4 is a gauge term)
 *    H6 = (eps/3) sum_{(S,Q)} | sum_{T: sum T = S, sum T^2 = Q} m_T w_T |^2
 * where T runs over the unordered triples {a,b,c} in [-N,N]^3, w_T = w_a w_b w_c, m_T = 3!/(multiplicities).
 * The classes with more than one triple give the angle dependent terms: exactly the vectors k with
 * sum k_j = sum k_j j = sum k_j j^2 = 0, |k|_1 <= 6.
 *
 * Data: w_j(0) = g_j <j>^{-M-1/2}, g_j independent standard complex Gaussian, restricted to
 *    1/2 <= sum |w_j|^2 <= 3 (as an annulus; rejection).
 * Output per seed: worst relative oscillation  max_j max_t | |w_j(t)|/|w_j(0)| - 1 |  and the mode.
 * Strang splitting: exact flow of H4, classical RK4 for H6.
 *
 * Usage: resonant_model N M eps T dt seed0 seed1
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
#define MAXN 8
#define MAXT 800
static int N, D, nT, nC;
static int tr[MAXT][3], cls[MAXT];
static double mult[MAXT];
static double eps;

static unsigned long long st;
static double unif(void){ st^=st<<13; st^=st>>7; st^=st<<17; return ((st>>11)+0.5)/9007199254740992.0; }
static cd gauss(void){ double r=sqrt(-log(unif())), p=2*M_PI*unif(); return r*cexp(I*p); }

static void setup(void){
  static int S[MAXT], Q[MAXT]; nT=0; nC=0;
  for(int a=0;a<D;a++)for(int b=a;b<D;b++)for(int c=b;c<D;c++){
    int x=a-N,y=b-N,z=c-N, s=x+y+z, q=x*x+y*y+z*z, k;
    tr[nT][0]=a;tr[nT][1]=b;tr[nT][2]=c;
    mult[nT]= (a==b&&b==c)?1:((a==b||b==c)?3:6);
    for(k=0;k<nC;k++) if(S[k]==s&&Q[k]==q) break;
    if(k==nC){S[k]=s;Q[k]=q;nC++;}
    cls[nT++]=k;
  }
}
static void rhs(const cd*w, cd*d){            /* i w' = eps * dH6/d conj(w) */
  cd z[MAXT]; memset(z,0,nC*sizeof(cd)); memset(d,0,D*sizeof(cd));
  for(int t=0;t<nT;t++) z[cls[t]]+=mult[t]*w[tr[t][0]]*w[tr[t][1]]*w[tr[t][2]];
  for(int t=0;t<nT;t++){
    cd f=z[cls[t]]*(mult[t]*eps/3), a=conj(w[tr[t][0]]), b=conj(w[tr[t][1]]), c=conj(w[tr[t][2]]);
    d[tr[t][0]]+=f*b*c; d[tr[t][1]]+=f*a*c; d[tr[t][2]]+=f*a*b;
  }
  for(int j=0;j<D;j++) d[j]*=-I;
}
int main(int c,char**v){
  N=atoi(v[1]); double M=atof(v[2]); eps=atof(v[3]); double T=atof(v[4]), dt=atof(v[5]);
  int s0=atoi(v[6]), s1=atoi(v[7]); D=2*N+1; setup();
  long nst=(long)(T/dt);
  for(int s=s0;s<s1;s++){
    st=88172645463325252ULL ^ (0x9E3779B97F4A7C15ULL*(unsigned long long)(s+1)); for(int i=0;i<30;i++) unif();
    cd w[2*MAXN+1],k1[2*MAXN+1],k2[2*MAXN+1],k3[2*MAXN+1],k4[2*MAXN+1],y[2*MAXN+1]; double m;
    do{ m=0; for(int j=0;j<D;j++){ int n=abs(j-N); if(n<1)n=1; w[j]=gauss()*pow(n,-M-0.5); m+=creal(w[j]*conj(w[j])); } }while(m<0.5||m>3);
    double I0[2*MAXN+1], worst=0; int wj=0; for(int j=0;j<D;j++) I0[j]=cabs(w[j]);
    for(long n=0;n<nst;n++){
      for(int j=0;j<D;j++) w[j]*=cexp(I*0.5*dt*creal(w[j]*conj(w[j])));
      rhs(w,k1); for(int j=0;j<D;j++) y[j]=w[j]+0.5*dt*k1[j];
      rhs(y,k2); for(int j=0;j<D;j++) y[j]=w[j]+0.5*dt*k2[j];
      rhs(y,k3); for(int j=0;j<D;j++) y[j]=w[j]+dt*k3[j];
      rhs(y,k4); for(int j=0;j<D;j++) w[j]+=dt/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]);
      for(int j=0;j<D;j++) w[j]*=cexp(I*0.5*dt*creal(w[j]*conj(w[j])));
      if(n%8==0) for(int j=0;j<D;j++){ double r=fabs(cabs(w[j])/I0[j]-1); if(r>worst){worst=r;wj=j-N;} }
    }
    double m2=0; for(int j=0;j<D;j++) m2+=creal(w[j]*conj(w[j]));
    printf("%d %.6e %d %.2e\n",s,worst,wj,fabs(m2/m-1)); fflush(stdout);
  }
  return 0;
}
