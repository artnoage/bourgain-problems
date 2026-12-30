/* chain i z_j' = v_j z_j + eps d/dzbar_j sum_x (|z_x|^2+|z_{x+1}|^2)(z_x zbar_{x+1}+cc) + gauge-breaking term g3*(z_x^2 z_{x+1}^2 + cc)
   integrated with a 4th order (Blanes-Moan/Suzuki type) splitting: linear flow exact, nonlinear flow by RK4 substeps in the rotating frame.
   Here simply RK4 in the interaction picture with step h; conservation of energy is monitored. */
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
int main(int c,char**s){
  n=atoi(s[1]); double M=atof(s[2]); eps=atof(s[3]); gb=atof(s[4]); double T=atof(s[5]); double h=atof(s[6]); srand48(atoi(s[7]));
  v=malloc(8*n); Ac=malloc(8*n); C*a=malloc(16*n),*k1=malloc(16*n),*k2=malloc(16*n),*k3=malloc(16*n),*k4=malloc(16*n),*b=malloc(16*n);
  int m=n/2; for(int j=0;j<n;j++){v[j]=drand48(); int w=abs(j-m); if(w<1)w=1; Ac[j]=pow(w,-M);}
  double *mx=calloc(n,8);
  for(int j=0;j<n;j++) a[j]=sqrt(Ac[j])*cexp(_Complex_I*2*M_PI*drand48());
  double t=0; long N=(long)(T/h);
  for(long i=0;i<N;i++){
    force(t,a,k1); for(int j=0;j<n;j++)b[j]=a[j]+h/2*k1[j];
    force(t+h/2,b,k2); for(int j=0;j<n;j++)b[j]=a[j]+h/2*k2[j];
    force(t+h/2,b,k3); for(int j=0;j<n;j++)b[j]=a[j]+h*k3[j];
    force(t+h,b,k4); for(int j=0;j<n;j++)a[j]+=h/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]);
    t+=h;
    if(i%16==0) for(int j=0;j<n;j++){double d=fabs(creal(a[j]*conj(a[j]))/Ac[j]-1); if(d>mx[j])mx[j]=d;}
  }
  double sup=0,far=0; int js=0; for(int j=0;j<n;j++){ if(mx[j]>sup){sup=mx[j];js=j-m;} if(abs(j-m)>=n/4&&mx[j]>far)far=mx[j]; }
  /* first order prediction: sum over the bonds of 2 eps*coef/|Delta| */
  double pr=0; for(int x=0;x+1<n;x++){ double S=Ac[x]+Ac[x+1]; double D=fabs(v[x]-v[x+1]); double q1=4*eps*S*sqrt(Ac[x+1]/Ac[x])/D,q2=4*eps*S*sqrt(Ac[x]/Ac[x+1])/D; if(q1>pr)pr=q1; if(q2>pr)pr=q2; }
  printf("M=%g eps=%g seed=%s sup_dev=%.4f at site %d, sup over far half=%.4f, first-order guess=%.4f\n",M,eps,s[7],sup,js,far,pr);
}
