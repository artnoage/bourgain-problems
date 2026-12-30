// Fast evaluation of T_E and m_S for step functions beta on the group Z/M (mesh 1/L, M = P L).
// Cells c = [a_c, b_c) subset [0, L) with beta = be_c (integers, in mesh units). All sums are plain sums (normalise outside).
#include <complex.h>
#include <stdlib.h>
#include <string.h>
typedef double complex C;
static inline long md(long a, long M){ a%=M; return a<0?a+M:a; }
// out[x] = sum_c sum_{y in cell c} f[x+y+be_c] g[x+y]
void T(long M,long nc,const long*a,const long*b,const long*be,const C*f,const C*g,C*out){
  memset(out,0,M*sizeof(C));
  #pragma omp parallel
  { C*P=malloc((2*M+1)*sizeof(C)); C*o=calloc(M,sizeof(C));
    #pragma omp for schedule(static)
    for(long c=0;c<nc;c++){ P[0]=0; long k=md(be[c],M); for(long z=0;z<M;z++){ long t=z+k; if(t>=M)t-=M; P[z+1]=P[z]+f[t]*g[z]; } C tot=P[M]; for(long z=1;z<=M;z++) P[M+z]=tot+P[z];
      for(long x=0;x<M;x++) o[x]+=P[x+b[c]]-P[x+a[c]]; }
    #pragma omp critical
    for(long x=0;x<M;x++) out[x]+=o[x];
    free(P); free(o); } }
// Hc[z] = sum_{y in c} h[z-y];  F[z+be] += conj(g[z]) Hc[z];  G[z] += conj(f[z+be]) Hc[z]   (which=1: F, 2: G)
void adj(long M,long nc,const long*a,const long*b,const long*be,const C*u,const C*h,C*out,int which){
  memset(out,0,M*sizeof(C)); C*P=malloc((2*M+1)*sizeof(C)); P[0]=0; for(long i=0;i<2*M;i++) P[i+1]=P[i]+h[i%M];
  #pragma omp parallel
  { C*o=calloc(M,sizeof(C));
    #pragma omp for schedule(static)
    for(long c=0;c<nc;c++){ long k=md(be[c],M); for(long z=0;z<M;z++){ // y in [a,b): z-y in (z-b, z-a] -> sum P[z-a+1+M]-P[z-b+1+M]
        C H=P[M+z-a[c]+1]-P[M+z-b[c]+1]; long t=z+k; if(t>=M)t-=M; if(which==1) o[t]+=conj(u[z])*H; else o[z]+=conj(u[t])*H; } }
    #pragma omp critical
    for(long x=0;x<M;x++) out[x]+=o[x];
    free(o); } free(P); }
// m_S(z,s) = #{y in E: y-z+s in E, be(y)+z in S, be(y-z+s) in S}, z = z0..z1-1 (integers), S = 0/1 array on Z/M
void mS(long M,long L,long nc,const long*a,const long*b,const long*be,const unsigned char*S,long z0,long z1,long s,double*out){
  long*Ph=calloc(L+1,sizeof(long)); unsigned char*u=calloc(L,1);
  for(long c=0;c<nc;c++) if(S[md(be[c],M)]) for(long y=a[c];y<b[c];y++) u[y]=1;
  for(long y=0;y<L;y++) Ph[y+1]=Ph[y]+u[y];
  #define PH(t) ((t)<=0?0:(t)>=L?Ph[L]:Ph[t])
  #pragma omp parallel for schedule(static)
  for(long z=z0;z<z1;z++){ long r=0; for(long c=0;c<nc;c++) if(S[md(be[c]+z,M)]) r+=PH(b[c]-z+s)-PH(a[c]-z+s); out[z-z0]=r; }
  free(Ph); free(u); }
