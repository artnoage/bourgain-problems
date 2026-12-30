/* n=2, b=2, bush: G_a(x,t)=e^{i(c_a x+c_a^2 t)} phi((x+2t c_a)/N, t/N^2), phi=exp(-pi(y^2+s^2)), c_a=(a+1/2)/N, a<N=2^j.
   R_p = int |G|^6 S^{-(6-p)} / (sum_a |G_a|_p^2)^{p/2}, S^2=sum_a |G_a|^2*w_a (tails cut at |y|>12), steps 1 in x and t. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <omp.h>
#define H 0.04
#define NY 302
#define NS 80
static double q[NS][NY];
int main(int ac,char**av){
  int jmax=ac>1?atoi(av[1]):6;
  #pragma omp parallel for schedule(dynamic)
  for(int is=0;is<NS;is++)for(int iy=0;iy<NY;iy++){double s=is*H,y=iy*H,z=0;
    for(int a=-50;a<=50;a++)for(int b=-50;b<=50;b++){double u=a*H,v=b*H;z+=exp(-2*M_PI*(u*u+v*v))*pow(1+fabs(y-u)+fabs(s-v),-3);}
    q[is][iy]=z*H*H;}
  double ps[5]={2,3,4,5,6};
  for(int j=1;j<=jmax;j++){int N=1<<j; long T=3L*N*N; double Q6[5]={0}; 
    #pragma omp parallel
    { long X=2*T+12L*N+4, n=2*X+1; double complex*G=malloc(n*sizeof*G); double*S=malloc(n*sizeof*S); double J[5]={0};
      #pragma omp for schedule(dynamic,8)
      for(long t=-T;t<T;t++){ double s=(double)t/N/N, as=fabs(s); int is=(int)(as/H); double fs=as/H-is; if(is>=NS-1)continue;
        long lo=n,hi=-1; double ct=fabs(2.0*t);
        long L=(long)(ct+12.0*N+2); if(L>X)L=X;
        for(long i=X-L;i<=X+L;i++){G[i]=0;S[i]=0;}
        for(int a=0;a<N;a++){ double c=(a+.5)/N, xc=-2*t*c; long i0=(long)ceil(xc-3.4*N), i1=(long)floor(xc+3.4*N);
          double complex e=cexp(_Complex_I*(c*i0+c*c*t)); double complex d=cexp(_Complex_I*c); double es=exp(-M_PI*s*s);
          for(long x=i0;x<=i1;x++){double y=(x-xc)/N; G[x+X]+=es*exp(-M_PI*y*y)*e; e*=d;}
          i0=(long)ceil(xc-11.9*N); i1=(long)floor(xc+11.9*N);
          for(long x=i0;x<=i1;x++){double y=fabs(x-xc)/N/H; int iy=(int)y; double f=y-iy; S[x+X]+=(1-fs)*((1-f)*q[is][iy]+f*q[is][iy+1])+fs*((1-f)*q[is+1][iy]+f*q[is+1][iy+1]);}
        }
        for(long i=X-L;i<=X+L;i++){ double g=creal(G[i])*creal(G[i])+cimag(G[i])*cimag(G[i]); if(S[i]>1e-14&&g>1e-26){ double r=g/S[i]; J[0]+=g*r*r; J[1]+=g*r*sqrt(r)*sqrt(g); J[2]+=g*g*r; J[3]+=g*g*sqrt(g)*sqrt(r); J[4]+=g*g*g; } }
      }
      #pragma omp critical
      for(int k=0;k<5;k++)Q6[k]+=J[k];
      free(G);free(S);
    }
    printf("j=%d N=%d ",j,N); for(int k=0;k<5;k++){double p=ps[k]; /* |G_a|_p^p = N^3/p */ double nm=pow(N*pow((double)N*N*N/p,2/p),p/2); printf(" p=%.0f: %.3f",p,Q6[k]/nm);} printf("\n"); fflush(stdout);
  }
}
