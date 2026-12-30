#include <math.h>
/* mean log|d_n|, d_n = (e - v_n) - 1/d_{n-1}, complex v_n = a+ib, W energies at once (real energies) */
#define W 8
void clyap(const double *a,const double *b,long n,const double *E,long m,double *L){
  for(long q=0;q<m;q+=W){
    double e[W],dr[W],di[W],p[W],s[W];
    for(int i=0;i<W;i++){e[i]=E[(q+i<m)?q+i:m-1];dr[i]=1e30;di[i]=0;p[i]=1;s[i]=0;}
    long k=0;
    while(k<n){ long k1=k+16; if(k1>n)k1=n;
      for(;k<k1;k++){ double ak=a[k],bk=b[k];
        for(int i=0;i<W;i++){ double nn=1.0/(dr[i]*dr[i]+di[i]*di[i]);
          double x=e[i]-ak-dr[i]*nn, y=-bk+di[i]*nn; dr[i]=x;di[i]=y; p[i]*=(x*x+y*y); } }
      for(int i=0;i<W;i++){s[i]+=0.5*log(p[i]);p[i]=1;}
    }
    for(int i=0;i<W;i++) if(q+i<m) L[q+i]=s[i]/n;
  }
}
