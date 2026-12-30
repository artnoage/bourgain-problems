#include <math.h>
#include <stdlib.h>
#include <string.h>
#define W 16
/* Sturm recursion d_n = E - v_n - 1/d_{n-1}; N(E)=fraction of positive d, L = mean log|d| ; W energies at once */
void ids_L(const double *v, long n, const double *E, long m, double *N, double *L){
  for(long b=0;b<m;b+=W){
    double e[W],d[W],c[W],p[W],s[W];
    for(int i=0;i<W;i++){ e[i]=E[(b+i<m)?b+i:m-1]; d[i]=1e300; c[i]=0; p[i]=1; s[i]=0; }
    long k=0;
    while(k<n){
      long k1=k+16; if(k1>n) k1=n;
      for(;k<k1;k++){
        double vk=v[k];
        for(int i=0;i<W;i++){
          d[i]=e[i]-vk-1.0/d[i];
          c[i]+=(d[i]>0)?1.0:0.0;
          p[i]*=fabs(d[i]);
        }
      }
      for(int i=0;i<W;i++){ s[i]+=log(p[i]); p[i]=1; }
    }
    for(int i=0;i<W;i++) if(b+i<m){ N[b+i]=c[i]/n; L[b+i]=s[i]/n; }
  }
}
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return (x>y)-(x<y);}
void strip(const double *r,const double *rt,long n,double eps,long nmu,double *out){
  double *t=malloc(n*sizeof(double)); long best=0; double bm=0,bb=0;
  for(long k=0;k<nmu;k++){
    double mu=-1+2.0*k/(nmu-1);
    for(long i=0;i<n;i++) t[i]=rt[i]-mu*r[i];
    qsort(t,n,sizeof(double),cmp);
    long j=0;
    for(long i=0;i<n;i++){ while(j<n&&t[j]<=t[i]+2*eps) j++; if(j-i>best){best=j-i;bm=mu;bb=t[i]+eps;} }
  }
  out[0]=best;out[1]=bm;out[2]=bb; free(t);
}
