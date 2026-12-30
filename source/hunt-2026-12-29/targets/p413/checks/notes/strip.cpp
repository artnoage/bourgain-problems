// Smallest Lyapunov exponent along the diagonal for H restricted to |n1-n2| <= w (Dirichlet),
// phi = 1/2, f = u delta_0, original units. Forward recursion for the Green's function.
// Numerical observation only; not used in any proof.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
typedef long double D;
int w; 
static void inv(vector<D>&a,int d){ // Gauss-Jordan with partial pivoting
  vector<D> b(d*d,0); for(int i=0;i<d;i++) b[i*d+i]=1;
  for(int c=0;c<d;c++){ int p=c; for(int r=c+1;r<d;r++) if(fabsl(a[r*d+c])>fabsl(a[p*d+c])) p=r;
    if(p!=c) for(int k=0;k<d;k++){ swap(a[p*d+k],a[c*d+k]); swap(b[p*d+k],b[c*d+k]); }
    D q=1/a[c*d+c]; for(int k=0;k<d;k++){ a[c*d+k]*=q; b[c*d+k]*=q; }
    for(int r=0;r<d;r++) if(r!=c){ D m=a[r*d+c]; if(m!=0) for(int k=0;k<d;k++){ a[r*d+k]-=m*a[c*d+k]; b[r*d+k]-=m*b[c*d+k]; } } }
  a=b; }
int main(int argc,char**argv){
  D lam=atof(argv[1]), u=atof(argv[2]), eps=atof(argv[3]); w=atoi(argv[4]); long N=atol(argv[5]); D th=argc>6?atof(argv[6]):0.1234567;
  D E=u+eps, om=(sqrtl(5.0L)-1)/2, tp=2*M_PIl; int d=2*w+1;
  // layer n: sites (n,n+j), j=-w..w ; hopping to layer n+1: (n,j)->(n+1,j-1)
  vector<D> g(d*d,0),A(d*d),X(d*d,0),Y(d*d); D lognorm=0; bool first=true;
  for(long n=0;n<N;n++){
    D c1=lam*cosl(tp*fmodl(th+n*om,1.0L));
    for(int i=0;i<d*d;i++) A[i]=0;
    for(int j=-w;j<=w;j++){ int i=j+w; D V=c1-lam*cosl(tp*fmodl(th+(n+j)*om+1000*om,1.0L)-tp*fmodl(1000*om,1.0L))+(j==0?u:0); A[i*d+i]=E-V; if(j<w){A[i*d+i+1]=-1;A[(i+1)*d+i]=-1;} }
    // subtract T^t g T : g from previous layer; site i (j) in layer n is reached from j+1 in layer n-1
    if(!first) for(int i=0;i+1<d;i++) for(int k=0;k+1<d;k++) A[i*d+k]-=g[(i+1)*d+k+1];
    inv(A,d); g=A;
    if(first){ X=g; first=false; }
    else { // G(1,n) = G(1,n-1) T g_n ; (X T)(r,k)=X(r,k+1)
      for(int r=0;r<d;r++) for(int c=0;c<d;c++){ D s=0; for(int k=0;k+1<d;k++) s+=X[r*d+k+1]*g[k*d+c]; Y[r*d+c]=s; }
      X=Y; }
    D m=0; for(int i=0;i<d*d;i++) m+=X[i]*X[i]; m=sqrtl(m); lognorm+=logl(m); for(int i=0;i<d*d;i++) X[i]/=m;
  }
  printf("lam %.3Lg u %.4Lg eps %.6Lg w %d N %ld  gamma_min %.8Lf\n",lam,u,eps,w,N,-lognorm/N);
}
