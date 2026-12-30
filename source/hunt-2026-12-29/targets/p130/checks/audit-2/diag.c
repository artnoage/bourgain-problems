/* same model and same random data as chain.c; prints energy H, total action, onset of growth; reports non-finite values */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#undef I
typedef double complex C;
int n; double *v,*Ac; double eps,gb;
static void force(double t,const C*a,C*da){
  static C z[4096],f[4096];
  for(int j=0;j<n;j++){ z[j]=a[j]*cexp(-1.0*_Complex_I*v[j]*t); f[j]=0; }
  for(int x=0;x+1<n;x++){
    C p=z[x],q=z[x+1]; double S=creal(p*conj(p))+creal(q*conj(q)); double G=2*creal(p*conj(q));
    f[x]+=p*G+S*q; f[x+1]+=q*G+S*p;
    f[x]+=gb*2*conj(p)*conj(q)*conj(q); f[x+1]+=gb*2*conj(q)*conj(p)*conj(p);
  }
  for(int j=0;j<n;j++) da[j]=-_Complex_I*eps*f[j]*cexp(_Complex_I*v[j]*t);
}
static double energy(double t,const C*a,double*act){
  double H=0,A=0; C z[4096];
  for(int j=0;j<n;j++){ z[j]=a[j]*cexp(-1.0*_Complex_I*v[j]*t); double r=creal(z[j]*conj(z[j])); H+=v[j]*r; A+=r; }
  for(int x=0;x+1<n;x++){ C p=z[x],q=z[x+1]; double S=creal(p*conj(p))+creal(q*conj(q)); H+=eps*(S*2*creal(p*conj(q))+gb*2*creal(p*p*q*q)); }
  *act=A; return H;
}
int main(int c,char**s){
  n=atoi(s[1]); double M=atof(s[2]); eps=atof(s[3]); gb=atof(s[4]); double T=atof(s[5]); double h=atof(s[6]); srand48(atoi(s[7])); int verbose=c>8;
  v=calloc(n,sizeof(double)); Ac=calloc(n,sizeof(double)); C*a=calloc(n,sizeof(C)),*k1=calloc(n,sizeof(C)),*k2=calloc(n,sizeof(C)),*k3=calloc(n,sizeof(C)),*k4=calloc(n,sizeof(C)),*b=calloc(n,sizeof(C));
  int m=n/2; for(int j=0;j<n;j++){v[j]=drand48(); int w=abs(j-m); if(w<1)w=1; Ac[j]=pow(w,-M);}
  double *mx=calloc(n,sizeof(double));
  for(int j=0;j<n;j++) a[j]=sqrt(Ac[j])*cexp(_Complex_I*2*M_PI*drand48());
  if(verbose){ printf("v near the centre:"); for(int j=m-5;j<=m+5;j++) printf(" [%d]%.5f",j-m,v[j]); printf("\n"); }
  double t=0,A0,A,H0=energy(0,a,&A0),H,dH=0,Amax=A0,onset=-1; long N=(long)(T/h); int bad=0; double tb=0;
  for(long i=0;i<N;i++){
    force(t,a,k1); for(int j=0;j<n;j++)b[j]=a[j]+h/2*k1[j];
    force(t+h/2,b,k2); for(int j=0;j<n;j++)b[j]=a[j]+h/2*k2[j];
    force(t+h/2,b,k3); for(int j=0;j<n;j++)b[j]=a[j]+h*k3[j];
    force(t+h,b,k4); for(int j=0;j<n;j++)a[j]+=h/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]);
    t+=h;
    if(i%16==0){
      H=energy(t,a,&A);
      if(!isfinite(A)||!isfinite(H)){bad=1;tb=t;break;}
      if(fabs(H-H0)>dH)dH=fabs(H-H0);
      if(A>Amax)Amax=A;
      if(onset<0&&A>2*A0){onset=t; if(verbose){printf("total action doubled at t=%.1f: H-H0=%.3e; actions:",t,H-H0); for(int j=m-4;j<=m+4;j++)printf(" [%d]%.3f",j-m,creal(a[j]*conj(a[j]))); printf("\n");}}
      for(int j=0;j<n;j++){double d=fabs(creal(a[j]*conj(a[j]))/Ac[j]-1); if(d>mx[j])mx[j]=d;}
    }
  }
  double sup=0,far=0; int js=0; for(int j=0;j<n;j++){ if(mx[j]>sup){sup=mx[j];js=j-m;} if(abs(j-m)>=n/4&&mx[j]>far)far=mx[j]; }
  printf("M=%g eps=%g gb=%g seed=%s h=%g sup_dev=%.4f at %d far=%.4f | H0=%.4f max|H-H0|=%.2e A0=%.4f Amax=%.4g onset=%.1f %s%.1f\n",M,eps,gb,s[7],h,sup,js,far,H0,dH,A0,Amax,onset,bad?"NONFINITE at t=":"finite to t=",bad?tb:t);
}
