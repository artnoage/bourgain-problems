/* i u_t = -u_xx + (b|u|^2 + f2|u|^4) u, odd 2pi-periodic u, Strang splitting on K points (spectrum |n|<K/2, products dealiased by K>=4*nmax only
   approximately; the high modes stay tiny).  Prints for every mode the largest relative change of its action.                                    */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex C;
#define K 128
static C tw[K]; static int rev[K];
static void init(void){int lg=0;while((1<<lg)<K)lg++;for(int i=0;i<K;i++){tw[i]=cexp(-2*M_PI*I*i/K);int r=0;for(int j=0;j<lg;j++)if(i>>j&1)r|=1<<(lg-1-j);rev[i]=r;}}
static void fft(C*a,int inv){for(int i=0;i<K;i++)if(i<rev[i]){C t=a[i];a[i]=a[rev[i]];a[rev[i]]=t;}
 for(int len=2;len<=K;len<<=1){int h=len/2,st=K/len;for(int i=0;i<K;i+=len)for(int j=0;j<h;j++){C w=tw[j*st];if(inv)w=conj(w);C x=a[i+j],y=a[i+j+h]*w;a[i+j]=x+y;a[i+j+h]=x-y;}}
 if(inv)for(int i=0;i<K;i++)a[i]/=K;}
int main(int c,char**v){ /* b f2 T h  n  j1 I1 ph1 ... */
 double b=atof(v[1]),f2=atof(v[2]),T=atof(v[3]),h=atof(v[4]);int n=atoi(v[5]);init();
 double I0[K/2]={0},mx[K/2]={0},mn[K/2];C q[K/2]={0};
 for(int k=0;k<n;k++){int j=atoi(v[6+3*k]);I0[j]=atof(v[7+3*k]);q[j]=sqrt(I0[j])*cexp(-I*atof(v[8+3*k]));}
 for(int j=0;j<K/2;j++){mn[j]=I0[j];mx[j]=I0[j];}
 static C u[K],e1[K];for(int i=0;i<K;i++)u[i]=0;
 for(int j=1;j<K/2;j++){u[j]=K*q[j]/(sqrt(2)*I);u[K-j]=-K*q[j]/(sqrt(2)*I);}     /* sqrt2 q sin jx = q/(sqrt2 i)(e^{ijx}-e^{-ijx}) */
 for(int i=0;i<K;i++){int m=i<=K/2?i:i-K;e1[i]=cexp(-I*h*0.5*m*(double)m);}
 long steps=(long)(T/h);
 for(long s=1;s<=steps;s++){
  for(int i=0;i<K;i++)u[i]*=e1[i];
  fft(u,1);for(int i=0;i<K;i++){double y=creal(u[i])*creal(u[i])+cimag(u[i])*cimag(u[i]);u[i]*=cexp(-I*h*(b*y+f2*y*y));}fft(u,0);
  for(int i=0;i<K;i++)u[i]*=e1[i];
  if(s%200==0){for(int j=1;j<K/2;j++){u[j]=(u[j]-u[K-j])/2;u[K-j]=-u[j];double J=2*(creal(u[j])*creal(u[j])+cimag(u[j])*cimag(u[j]))/((double)K*K);if(J>mx[j])mx[j]=J;if(J<mn[j])mn[j]=J;}u[0]=0;u[K/2]=0;}
 }
 for(int k=0;k<n;k++){int j=atoi(v[6+3*k]);printf(" mode %d: I in [%.6g, %.6g], relative change -%.4f +%.4f;",j,mn[j],mx[j],1-mn[j]/I0[j],mx[j]/I0[j]-1);}
 double o=0;for(int j=1;j<K/2;j++)if(I0[j]==0&&mx[j]>o)o=mx[j];printf(" largest action of the other modes %.2g\n",o);return 0;}
