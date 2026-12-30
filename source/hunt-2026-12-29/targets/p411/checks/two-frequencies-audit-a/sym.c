// conics A X^2 + C Y^2 + F = 0 centred at (1/2,1/2): most points of P_L on one of them (non degenerate, not a pair of axis-parallel lines)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long double ld;
int main(int argc,char**argv){ int L=atoi(argv[1]); ld w1=strtold(argv[2],0),w2=strtold(argv[3],0); int n=(L+1)*(L+1);
 ld*X=malloc(n*sizeof(ld)),*Y=malloc(n*sizeof(ld)); int*w=malloc(n*sizeof(int));
 for(int i=0;i<=L;i++) for(int j=0;j<=L;j++){ ld a=i*w1; a-=floorl(a); a-=0.5L; ld b=j*w2; b-=floorl(b); b-=0.5L; X[i*(L+1)+j]=a*a; Y[i*(L+1)+j]=b*b; w[i*(L+1)+j]=(i?2:1)*(j?2:1);} 
 int best=0,bp=-1,bq=-1;
 #pragma omp parallel for schedule(dynamic)
 for(int p=0;p<n;p++){ int lb=0,lp=-1,lq=-1; for(int q=p+1;q<n;q++){ ld dx=X[q]-X[p],dy=Y[q]-Y[p]; if(fabsl(dx)<1e-14L||fabsl(dy)<1e-14L) continue; ld F=X[p]*dy-Y[p]*dx; if(fabsl(F)<1e-14L) continue; int c=0; for(int r=0;r<n;r++) if(fabsl((X[r]-X[p])*dy-(Y[r]-Y[p])*dx)<3e-18L) c+=w[r]; if(c>lb){lb=c;lp=p;lq=q;} }
  #pragma omp critical
  if(lb>best){best=lb;bp=lp;bq=lq;} }
 printf("L=%d symmetric conics: max %d points (through k=(%d,%d),(%d,%d)); L^0.7=%.1Lf\n",L,best,bp/(L+1),bp%(L+1),bq/(L+1),bq%(L+1),powl(L,0.7L)); return 0;}
