// exact minimum over all patterns (l,iota) with m in {3,4} of  max_y |sum_i l_i phi_iota(i)(y)^2|   and of |sum l_i E_i|
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <omp.h>
#include <immintrin.h>
using namespace std;
extern "C" {
// P: n x n, row = site y, column = eigenvector a (double). returns min G and the quadruple
double min_gradient(int n,const double*P,int*quad,int nthreads){
  size_t N=(size_t)n*(n+1)/2; vector<int> A(N),B(N); size_t k=0;
  for(int a=0;a<n;a++)for(int b=a;b<n;b++){A[k]=a;B[k]=b;k++;}
  vector<float> Q((size_t)n*N);
  #pragma omp parallel for num_threads(nthreads)
  for(int y=0;y<n;y++){float*q=&Q[(size_t)y*N];const double*p=P+(size_t)y*n;size_t k=0;for(int a=0;a<n;a++)for(int b=a;b<n;b++)q[k++]=(float)(p[a]+p[b]);}
  vector<int> peak(n);
  for(int a=0;a<n;a++){int m=0;for(int y=0;y<n;y++)if(P[(size_t)y*n+a]>P[(size_t)m*n+a])m=y;peak[a]=m;}
  double best=1e9; int bq[4]={-1,-1,-1,-1};
  auto full=[&](int a,int b,int c,int d,double lim){double g=0;for(int y=0;y<n;y++){const double*p=P+(size_t)y*n;double v=fabs(p[a]+p[b]-p[c]-p[d]);if(v>g){g=v;if(g>=lim)return g;}}return g;};
  #pragma omp parallel num_threads(nthreads)
  {
    #pragma omp for schedule(dynamic,64)
    for(size_t i=0;i<N;i++){
      int a=A[i],b=B[i];
      int ys[8];ys[0]=peak[a];ys[1]=peak[b];
      for(int j=2;j<8;j++)ys[j]=(int)(((uint64_t)(j*2654435761u)+i*40503u)%n);
      // two of them: sites with the largest value of P_a+P_b away from the peaks (cheap choice: neighbours of the peaks)
      ys[2]=min(n-1,peak[a]+1);ys[3]=max(0,peak[b]-1);
      const float*q[8];float v[8];for(int j=0;j<8;j++){q[j]=&Q[(size_t)ys[j]*N];v[j]=q[j][i];}
      float lim=(float)best*1.00001f+1e-7f;
      size_t j=i+1;
      __m256 sgn=_mm256_set1_ps(-0.0f);
      for(;j+8<=N;j+=8){
        __m256 L=_mm256_set1_ps(lim);
        int mask=0xff;
        for(int r=0;r<8;r++){
          __m256 d=_mm256_andnot_ps(sgn,_mm256_sub_ps(_mm256_loadu_ps(q[r]+j),_mm256_set1_ps(v[r])));
          mask&=_mm256_movemask_ps(_mm256_cmp_ps(d,L,_CMP_LE_OQ)); if(!mask)break;
        }
        while(mask){int t=__builtin_ctz(mask);mask&=mask-1;size_t jj=j+t;int c=A[jj],d=B[jj];
          if(c==a||c==b||d==a||d==b)continue; if(a==b&&c==d)continue;
          double g=full(a,b,c,d,best);
          if(g<best){
            #pragma omp critical
            {if(g<best){best=g;bq[0]=a;bq[1]=b;bq[2]=c;bq[3]=d;}}
            lim=(float)best*1.00001f+1e-7f;
          }}
      }
      for(;j<N;j++){int c=A[j],d=B[j];if(c==a||c==b||d==a||d==b)continue;if(a==b&&c==d)continue;double g=full(a,b,c,d,best);
        if(g<best){
          #pragma omp critical
          {if(g<best){best=g;bq[0]=a;bq[1]=b;bq[2]=c;bq[3]=d;}}}}
    }
  }
  for(int i=0;i<4;i++)quad[i]=bq[i];
  return best;
}
// min |E_a+E_b-E_c-E_d| over m in {3,4}
double min_f(int n,const double*E,int*quad){
  size_t N=(size_t)n*(n+1)/2; struct R{double s;int a,b;}; vector<R> v(N);size_t k=0;
  for(int a=0;a<n;a++)for(int b=a;b<n;b++)v[k++]={E[a]+E[b],a,b};
  sort(v.begin(),v.end(),[](const R&x,const R&y){return x.s<y.s;});
  double best=1e9;
  for(size_t i=0;i<N;i++)for(size_t j=i+1;j<N&&v[j].s-v[i].s<best;j++){
    if(v[i].a==v[j].a||v[i].a==v[j].b||v[i].b==v[j].a||v[i].b==v[j].b)continue; if(v[i].a==v[i].b&&v[j].a==v[j].b)continue;
    best=v[j].s-v[i].s;quad[0]=v[i].a;quad[1]=v[i].b;quad[2]=v[j].a;quad[3]=v[j].b;}
  return best;}
}
