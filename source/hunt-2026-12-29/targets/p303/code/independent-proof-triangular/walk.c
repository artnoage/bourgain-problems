// direct evolution with absorption at the origin.
// usage: walk N  < coin (9 complex numbers row major: re im ...)
// output: a_n for n=3,6,...,N  (9 complex, a_n[i][j] = amplitude final i, initial j)
#include <stdio.h>
#include <stdlib.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
int main(int argc,char**argv){
  int N=atoi(argv[1]); int L=N/3+2; int W=2*L+1;
  double cr[18]; for(int i=0;i<18;i++) if(scanf("%lf",&cr[i])!=1) return 1;
  cd C[3][3]; for(int i=0;i<3;i++)for(int j=0;j<3;j++) C[i][j]=cr[2*(3*i+j)]+I*cr[2*(3*i+j)+1];
  // step vectors: v1=(1,0), v2=(0,1), v0=(-1,-1)
  int vx[3]={-1,1,0}, vy[3]={-1,0,1};
  size_t sz=(size_t)W*W*3;
  cd*psi[3]; cd*nw[3];
  for(int s=0;s<3;s++){psi[s]=calloc(sz,sizeof(cd)); nw[s]=calloc(sz,sizeof(cd)); psi[s][((size_t)L*W+L)*3+s]=1.0;}
  for(int n=1;n<=N;n++){
    int m=n<L-1?n:L-1;           // positions after n-1 steps within |x|,|y| <= min(n-1,L-1)
    int rem=(N-n)/1;             // remaining steps
    #pragma omp parallel for schedule(dynamic)
    for(int s=0;s<3;s++){
      memset(nw[s],0,sz*sizeof(cd));
      for(int x=-m;x<=m;x++)for(int y=-m;y<=m;y++){
        // need n steps; site (x,y) ; drop if it can not return in time
        cd*p=psi[s]+((size_t)(x+L)*W+(y+L))*3;
        if(p[0]==0&&p[1]==0&&p[2]==0) continue;
        for(int j=0;j<3;j++){
          cd v=C[j][0]*p[0]+C[j][1]*p[1]+C[j][2]*p[2];
          int X=x+vx[j],Y=y+vy[j];
          // minimal number of steps back to 0 from (X,Y): need (k0,k1,k2)>=0 with k1-k0=-X,k2-k0=-Y
          int k0=0; if(X>k0)k0=X; if(Y>k0)k0=Y; int need=(k0-X)+(k0-Y)+k0;
          if(need>rem) continue;
          if(X<-L||X>L||Y<-L||Y>L) continue;
          nw[s][((size_t)(X+L)*W+(Y+L))*3+j]+=v;
        }
      }
    }
    size_t o=((size_t)L*W+L)*3;
    if(n%3==0){ printf("%d",n); for(int i=0;i<3;i++)for(int s=0;s<3;s++) printf(" %.17g %.17g",creal(nw[s][o+i]),cimag(nw[s][o+i])); printf("\n"); }
    for(int s=0;s<3;s++){ for(int i=0;i<3;i++) nw[s][o+i]=0; cd*t=psi[s];psi[s]=nw[s];nw[s]=t; }
  }
  return 0;
}
