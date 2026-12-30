// T1d: exhaustive parabolas s=a t^2+b t+c through 3 points of P_L, max number of points within eta (vertical), and random conics through 5 points.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long double ld;
int main(int argc,char**argv){
  int L=atoi(argv[1]); ld w1=strtold(argv[2],0), w2=strtold(argv[3],0); ld eta=strtold(argv[4],0);
  int n=(2*L+1)*(2*L+1); ld*x=malloc(n*sizeof(ld)),*y=malloc(n*sizeof(ld)); int c=0;
  for(int a=-L;a<=L;a++) for(int b=-L;b<=L;b++){ld t=a*w1; t-=floorl(t); ld s=b*w2; s-=floorl(s); x[c]=t;y[c]=s;c++;}
  int best=0,bestnl=0; long hist[64]={0};
  #pragma omp parallel for schedule(dynamic) reduction(max:best,bestnl)
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){ if(fabsl(x[i]-x[j])<1e-12L) continue;
    ld s1=(y[j]-y[i])/(x[j]-x[i]);
    for(int k=j+1;k<n;k++){ if(fabsl(x[k]-x[i])<1e-12L||fabsl(x[k]-x[j])<1e-12L) continue;
      ld s2=(y[k]-y[i])/(x[k]-x[i]); ld a=(s2-s1)/(x[k]-x[j]);
      int cnt=0; for(int q=0;q<n;q++){ ld f=y[i]+(x[q]-x[i])*(s1+a*(x[q]-x[j])); if(fabsl(f-y[q])<eta) cnt++; }
      if(cnt>best) best=cnt; if(fabsl(a)>1e-9L && cnt>bestnl) bestnl=cnt; } }
  printf("L=%d n=%d eta=%.1Le: max points on a parabola/line %d, on a genuine parabola %d ; L^0.7=%.2Lf\n",L,n,eta,best,bestnl,powl(L,0.7L));
}
