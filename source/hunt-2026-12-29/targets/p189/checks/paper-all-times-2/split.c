/* i q_x' = V_x q_x + q_{x-1}+q_{x+1} + b_x |q_x|^2 q_x on n sites (path).
   Strang splitting composed to order 8 (Kahan-Li, 17 stages).  Linear part: exact matrix exponentials. */
#include <complex.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef double complex cd;
static const double w8[9]={0.13020248308889008087881763,0.56116298177510838456196441,-0.38947496264484728640807860,
 0.15884190655515560089621075,-0.39590389413323757733623154,0.18453964097831570709183254,0.25837438768632204729397911,
 0.29501172360931029887096624,-0.60550853383003451169892108};
void run(int n,const double*lam,const double*phi /* phi[j*n+x] */,const double*b,const double*q0re,const double*q0im,
         double dt,int sub,int nsamp,double*out /* nsamp*n*2: u_j */){
  double w[17];for(int i=0;i<17;i++)w[i]=w8[i<=8?i:16-i];
  cd*M=malloc(sizeof(cd)*18*n*n);
  for(int s=0;s<18;s++){double h= s==0? w[0]/2: s==17? w[16]/2:(w[s-1]+w[s])/2; 
    for(int x=0;x<n;x++)for(int y=0;y<n;y++){cd z=0;for(int j=0;j<n;j++)z+=phi[j*n+x]*phi[j*n+y]*cexp(-I*lam[j]*h*dt);M[s*n*n+x*n+y]=z;}}
  cd q[16],r[16];for(int x=0;x<n;x++)q[x]=q0re[x]+I*q0im[x];
  for(int k=0;k<nsamp;k++){
    for(int j=0;j<n;j++){cd z=0;for(int x=0;x<n;x++)z+=phi[j*n+x]*q[x];out[2*(k*n+j)]=creal(z);out[2*(k*n+j)+1]=cimag(z);}
    for(int m=0;m<sub;m++){
      for(int s=0;s<18;s++){
        for(int x=0;x<n;x++){cd z=0;for(int y=0;y<n;y++)z+=M[s*n*n+x*n+y]*q[y];r[x]=z;}
        if(s<17){for(int x=0;x<n;x++){double p=creal(r[x])*creal(r[x])+cimag(r[x])*cimag(r[x]);r[x]*=cexp(-I*b[x]*p*w[s]*dt);}}
        memcpy(q,r,sizeof(cd)*n);
      }}}
  free(M);}
