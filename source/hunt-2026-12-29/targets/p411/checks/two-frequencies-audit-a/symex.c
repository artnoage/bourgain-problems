// exact version of sym.c for w1=sqrt2-1, w2=sqrt3-1 : integer arithmetic over the basis 1,sqrt2,sqrt3,sqrt6
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
int main(int argc,char**argv){ int L=atoi(argv[1]); int n=(L+1)*(L+1); ll*a=malloc(n*8),*b=malloc(n*8),*c=malloc(n*8),*d=malloc(n*8); int*w=malloc(n*sizeof(int));
 for(int i=0;i<=L;i++) for(int j=0;j<=L;j++){ int p=i*(L+1)+j; ll u=2*i+2*(ll)floorl(i*(sqrtl(2)-1))+1, v=2*j+2*(ll)floorl(j*(sqrtl(3)-1))+1; a[p]=8LL*i*i+u*u; b[p]=-4LL*i*u; c[p]=12LL*j*j+v*v; d[p]=-4LL*j*v; w[p]=(i?2:1)*(j?2:1);} 
 int best=0,bp=0,bq=0;
 #pragma omp parallel for schedule(dynamic)
 for(int p=0;p<n;p++){ int lb=0,lq=-1; for(int q=p+1;q<n;q++){ ll A=a[q]-a[p],B=b[q]-b[p],C=c[q]-c[p],D=d[q]-d[p]; if((!A&&!B)||(!C&&!D)) continue;
   // F = X_p dY - Y_p dX over the basis
   ll f1=a[p]*C-c[p]*A,f2=b[p]*C-c[p]*B,f3=a[p]*D-d[p]*A,f4=b[p]*D-d[p]*B; if(!f1&&!f2&&!f3&&!f4) continue; int s=0;
   for(int r=0;r<n;r++){ ll E=a[r]-a[p],F=b[r]-b[p],G=c[r]-c[p],H=d[r]-d[p]; if(E*C==G*A && F*C==G*B && E*D==H*A && F*D==H*B) s+=w[r]; } if(s>lb){lb=s;lq=q;} }
  #pragma omp critical
  if(lb>best){best=lb;bp=p;bq=lq;} }
 printf("exact, L=%d: max %d points on a symmetric conic (through k=(%d,%d),(%d,%d)); L^0.7=%.1f\n",L,best,bp/(L+1),bp%(L+1),bq/(L+1),bq%(L+1),pow(L,0.7)); return 0;}
