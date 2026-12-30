// i u' = H u + g b_x |u_x|^2 u_x , 8 lanes (different g or different data), Strang splitting with the exact (banded) exp(-i dt H)
#include <immintrin.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define L 8
typedef __m512d v;
static inline void phase(int n,const double*b,v gdt,double*re,double*im){
  for(int x=0;x<n;x++){
    v r=_mm512_load_pd(re+L*x),i=_mm512_load_pd(im+L*x);
    v s=_mm512_fmadd_pd(r,r,_mm512_mul_pd(i,i));
    v a=_mm512_mul_pd(_mm512_mul_pd(s,gdt),_mm512_set1_pd(b[x]));
    v a2=_mm512_mul_pd(a,a);
    v c=_mm512_set1_pd(1.0),t=_mm512_set1_pd(1.0);
    // Horner for cos and sin up to a^20
    v pc=_mm512_set1_pd(1.0),ps=_mm512_set1_pd(1.0);
    for(int k=10;k>=1;k--){
      pc=_mm512_fnmadd_pd(_mm512_mul_pd(a2,_mm512_set1_pd(1.0/((2.0*k-1)*(2.0*k)))),pc,c);
      ps=_mm512_fnmadd_pd(_mm512_mul_pd(a2,_mm512_set1_pd(1.0/((2.0*k)*(2.0*k+1)))),ps,t);
    }
    ps=_mm512_mul_pd(ps,a);
    // multiply by exp(-i a)
    _mm512_store_pd(re+L*x,_mm512_fmadd_pd(r,pc,_mm512_mul_pd(i,ps)));
    _mm512_store_pd(im+L*x,_mm512_fmsub_pd(i,pc,_mm512_mul_pd(r,ps)));
  }
}
static inline void lin(int n,int m,const double*Ur,const double*Ui,const double*re,const double*im,double*re2,double*im2){
  for(int x=0;x<n;x++){
    v sr=_mm512_setzero_pd(),si=_mm512_setzero_pd();
    int lo=x-m<0?0:x-m,hi=x+m>=n?n-1:x+m;
    const double*ur=Ur+(size_t)x*(2*m+1)-(x-m),*ui=Ui+(size_t)x*(2*m+1)-(x-m);
    for(int y=lo;y<=hi;y++){
      v a=_mm512_set1_pd(ur[y]),c=_mm512_set1_pd(ui[y]);
      v r=_mm512_load_pd(re+L*y),i=_mm512_load_pd(im+L*y);
      sr=_mm512_fmadd_pd(a,r,sr); sr=_mm512_fnmadd_pd(c,i,sr);
      si=_mm512_fmadd_pd(a,i,si); si=_mm512_fmadd_pd(c,r,si);
    }
    _mm512_store_pd(re2+L*x,sr); _mm512_store_pd(im2+L*x,si);
  }
}
// psi: n x n (row j = eigenvector j). outputs per lane: Jmax[n][L],Jmin[n][L],Qmax[n][L],Wmin[n][L]; dphi[n][L] accumulated phase of c_j relative to -E_j t
int run(int n,int m,const double*Ur,const double*Ui,const double*psi,const double*E,const double*b,const double*g,double dt,long nsamp,int every,int r,
        double*re0,double*im0,double*Jmax,double*Jmin,double*Qmax,double*Wmin,double*dphi,double*hist,int nhist){
  double*re=aligned_alloc(64,sizeof(double)*L*n),*im=aligned_alloc(64,sizeof(double)*L*n),*re2=aligned_alloc(64,sizeof(double)*L*n),*im2=aligned_alloc(64,sizeof(double)*L*n);
  double*cr=aligned_alloc(64,sizeof(double)*L*n),*ci=aligned_alloc(64,sizeof(double)*L*n),*pr=aligned_alloc(64,sizeof(double)*L*n),*pi=aligned_alloc(64,sizeof(double)*L*n);
  memcpy(re,re0,sizeof(double)*L*n); memcpy(im,im0,sizeof(double)*L*n);
  v gd=_mm512_mul_pd(_mm512_loadu_pd(g),_mm512_set1_pd(dt)),gh=_mm512_mul_pd(gd,_mm512_set1_pd(0.5));
  for(long s=0;s<=nsamp;s++){
    if(s>0){
      phase(n,b,gh,re,im);
      for(int k=0;k<every;k++){
        lin(n,m,Ur,Ui,re,im,re2,im2);
        double*t=re;re=re2;re2=t; t=im;im=im2;im2=t;
        phase(n,b,(k==every-1)?gh:gd,re,im);
      }
    }
    // modes
    for(int j=0;j<n;j++){
      v sr=_mm512_setzero_pd(),si=_mm512_setzero_pd();
      const double*p=psi+(size_t)j*n;
      for(int x=0;x<n;x++){v a=_mm512_set1_pd(p[x]); sr=_mm512_fmadd_pd(a,_mm512_load_pd(re+L*x),sr); si=_mm512_fmadd_pd(a,_mm512_load_pd(im+L*x),si);}
      _mm512_store_pd(cr+L*j,sr); _mm512_store_pd(ci+L*j,si);
    }
    double tau=dt*every;
    for(int j=0;j<n;j++){
      double ce=cos(E[j]*tau),se=sin(E[j]*tau);
      for(int l=0;l<L;l++){
        double J=cr[L*j+l]*cr[L*j+l]+ci[L*j+l]*ci[L*j+l];
        if(s==0){Jmax[L*j+l]=Jmin[L*j+l]=J; dphi[L*j+l]=0;}
        else{
          if(J>Jmax[L*j+l])Jmax[L*j+l]=J; if(J<Jmin[L*j+l])Jmin[L*j+l]=J;
          // c(t)/ (e^{-i E tau} c(t-tau))
          double a=pr[L*j+l]*ce+pi[L*j+l]*se,c=pi[L*j+l]*ce-pr[L*j+l]*se;
          dphi[L*j+l]+=atan2(ci[L*j+l]*a-cr[L*j+l]*c,cr[L*j+l]*a+ci[L*j+l]*c);
        }
      }
    }
    memcpy(pr,cr,sizeof(double)*L*n); memcpy(pi,ci,sizeof(double)*L*n);
    for(int l=0;l<L;l++){
      double sum=0; 
      static __thread double *cum=0; static __thread int cn=0; if(cn<n+1){free(cum);cum=malloc(sizeof(double)*(n+1));cn=n+1;}
      cum[0]=0;
      for(int x=0;x<n;x++){double q=re[L*x+l]*re[L*x+l]+im[L*x+l]*im[L*x+l]; sum+=q; cum[x+1]=sum; if(s==0||q>Qmax[L*x+l])Qmax[L*x+l]=q;}
      for(int x=0;x<n;x++){int lo=x-r<0?0:x-r,hi=x+r>=n?n-1:x+r; double w=cum[hi+1]-cum[lo]; if(s==0||w<Wmin[L*x+l])Wmin[L*x+l]=w;}
      // history: max_j |J_j/J_j(0) -1| is made in python from snapshots; here store the second moment and the participation number
      if(nhist>0){ long st=nsamp/nhist; if(st<1)st=1; if(s%st==0 && s/st<nhist){ double m2=0,p2=0; for(int x=0;x<n;x++){double q=re[L*x+l]*re[L*x+l]+im[L*x+l]*im[L*x+l]; double d=x-(n-1)/2; m2+=d*d*q; p2+=q*q;} hist[(s/st)*L*3+3*l]=sum; hist[(s/st)*L*3+3*l+1]=m2/sum; hist[(s/st)*L*3+3*l+2]=sum*sum/p2; } }
    }
  }
  memcpy(re0,re,sizeof(double)*L*n); memcpy(im0,im,sizeof(double)*L*n);
  free(re);free(im);free(re2);free(im2);free(cr);free(ci);free(pr);free(pi);
  return 0;
}
