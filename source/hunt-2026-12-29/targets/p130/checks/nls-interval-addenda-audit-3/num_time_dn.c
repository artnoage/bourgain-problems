/* i u_t = -u_xx + (b|u|^2+f2|u|^4)u on (0,pi), DN (u(0)=u_x(pi)=0), index j=0,1,.. stands for the mode w=2j+1, collocation in x_k=(k+1/2)pi/NX (discrete cosine transform),
   splitting of order 8 (Kahan-Li, 17 stages).  Output: weighted Birkhoff means of the phase increments and of |q_j|^2.
   usage: ./num_time eps b f2 T h Kout c0 c1 ... (I_j = eps c_j) ; phases theta_j = 0.7 j^2+0.3 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NX 24
static double E[NX][NX];          /* E[k][j]=e_j(x_k) */
static double ET[NX][NX];
static double g[17]={0.13020248308889008087881763,0.56116298177510838456196441,-0.38947496264484728640807860,
 0.15884190655515560089621075,-0.39590389413323757733623154,0.18453964097831570709183254,0.25837438768632204729397911,
 0.29501172360931029887096624,-0.60550853383003451169892108,0.29501172360931029887096624,0.25837438768632204729397911,
 0.18453964097831570709183254,-0.39590389413323757733623154,0.15884190655515560089621075,-0.38947496264484728640807860,
 0.56116298177510838456196441,0.13020248308889008087881763};
int main(int c,char**v){
  double eps=atof(v[1]),b=atof(v[2]),f2=atof(v[3]),T=atof(v[4]),h=atof(v[5]);int K=atoi(v[6]);
  double qr[NX]={0},qi[NX]={0},ur[NX],ui[NX];
  for(int k=0;k<NX;k++)for(int j=0;j<NX;j++){double x=(k+0.5)*M_PI/NX;E[k][j]=sqrt(2)*sin((j+0.5)*x);ET[j][k]=E[k][j]/NX;}
  for(int j=0;j<=K&&7+j<c;j++){double a=sqrt(eps*atof(v[7+j])),th=0.7*j*j+0.3;qr[j]=a*cos(th);qi[j]=-a*sin(th);}
  double lc[18][NX],ls[18][NX];
  for(int s=0;s<=17;s++){double t=(s==0?0.5*g[0]:s==17?0.5*g[16]:0.5*(g[s-1]+g[s]))*h;
    for(int j=0;j<NX;j++){lc[s][j]=cos((j+.5)*(j+.5)*t);ls[s][j]=-sin((j+.5)*(j+.5)*t);}}
  long n=(long)(T/h+0.5);
  int S=8; /* sample every S steps */
  long M=n/S; double W=0,om[NX]={0},I[NX]={0},I2[NX]={0};double pr[NX],pi_[NX];memcpy(pr,qr,sizeof pr);memcpy(pi_,qi,sizeof pi_);
  for(long m=1;m<M;m++){
    for(int q=0;q<S;q++){
      for(int s=0;s<17;s++){
        for(int j=0;j<NX;j++){double a=qr[j]*lc[s][j]-qi[j]*ls[s][j],d=qr[j]*ls[s][j]+qi[j]*lc[s][j];qr[j]=a;qi[j]=d;}
        for(int k=0;k<NX;k++){double a=0,d=0;for(int j=0;j<NX;j++){a+=E[k][j]*qr[j];d+=E[k][j]*qi[j];}ur[k]=a;ui[k]=d;}
        for(int k=0;k<NX;k++){double y=ur[k]*ur[k]+ui[k]*ui[k],ph=-(b*y+f2*y*y)*g[s]*h,co=cos(ph),si=sin(ph);
          double a=ur[k]*co-ui[k]*si,d=ur[k]*si+ui[k]*co;ur[k]=a;ui[k]=d;}
        for(int j=0;j<NX;j++){double a=0,d=0;for(int k=0;k<NX;k++){a+=ET[j][k]*ur[k];d+=ET[j][k]*ui[k];}qr[j]=a;qi[j]=d;}
      }
      for(int j=0;j<NX;j++){double a=qr[j]*lc[17][j]-qi[j]*ls[17][j],d=qr[j]*ls[17][j]+qi[j]*lc[17][j];qr[j]=a;qi[j]=d;}
    }
    double t=(double)m/M,w=exp(-1/(t*(1-t)));W+=w;
    for(int j=0;j<=K;j++){ /* increment of -arg q_j minus j^2*S*h, taken mod 2pi near 0 */
      double re=qr[j]*pr[j]+qi[j]*pi_[j],im=qi[j]*pr[j]-qr[j]*pi_[j];
      double al=(j+.5)*(j+.5)*S*h,cr=re*cos(al)-im*sin(al),ci=re*sin(al)+im*cos(al);
      om[j]+=w*(-atan2(ci,cr))/(S*h);
      double A=0.5*(qr[j]*qr[j]+qi[j]*qi[j]+pr[j]*pr[j]+pi_[j]*pi_[j]);I[j]+=w*A;I2[j]+=w*A*A;}
    memcpy(pr,qr,sizeof pr);memcpy(pi_,qi,sizeof pi_);
  }
  for(int j=0;j<=K;j++)printf("%d %.17g %.17g %.3e\n",j,om[j]/W,I[j]/W,sqrt(fabs(I2[j]/W-I[j]*I[j]/W/W)));
  return 0;}
