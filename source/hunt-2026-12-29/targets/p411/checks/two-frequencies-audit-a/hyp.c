// (1) exhaustive hyperbolas t s = A t + B s + C through 3 points of P_L (axis-parallel asymptotes); (2) exhaustive non-degenerate conics through 5 points for small L
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef long double ld;
static int gauss(ld M[5][6], ld*v){ // null vector of a 5x6 matrix
  int piv[5]; int used[6]={0}; int r=0;
  for(int s=0;s<5;s++){ int br=-1,bc=-1; ld bm=1e-9L; for(int i=r;i<5;i++) for(int c=0;c<6;c++) if(!used[c]&&fabsl(M[i][c])>bm){bm=fabsl(M[i][c]);br=i;bc=c;} if(br<0) return 0;
    for(int c=0;c<6;c++){ld t=M[r][c];M[r][c]=M[br][c];M[br][c]=t;} ld p=M[r][bc]; for(int c=0;c<6;c++) M[r][c]/=p; for(int i=0;i<5;i++) if(i!=r){ld f=M[i][bc]; for(int c=0;c<6;c++) M[i][c]-=f*M[r][c];} used[bc]=1; piv[r]=bc; r++; }
  int fr=0; while(used[fr]) fr++; for(int c=0;c<6;c++) v[c]=0; v[fr]=1; for(int i=0;i<5;i++) v[piv[i]]=-M[i][fr]; ld m=0; for(int c=0;c<6;c++) if(fabsl(v[c])>m) m=fabsl(v[c]); for(int c=0;c<6;c++) v[c]/=m; return 1; }
int main(int argc,char**argv){
  int mode=atoi(argv[1]); int L=atoi(argv[2]); ld w1=strtold(argv[3],0), w2=strtold(argv[4],0);
  int n=(2*L+1)*(2*L+1); ld*x=malloc(n*sizeof(ld)),*y=malloc(n*sizeof(ld)); int c=0;
  for(int a=-L;a<=L;a++) for(int b=-L;b<=L;b++){ld t=a*w1; t-=floorl(t); ld s=b*w2; s-=floorl(s); x[c]=t;y[c]=s;c++;}
  int best=0;
  if(mode==1){
  #pragma omp parallel for schedule(dynamic) reduction(max:best)
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) for(int k=j+1;k<n;k++){
    // solve A x + B y + C = x y
    ld a11=x[j]-x[i],a12=y[j]-y[i],r1=x[j]*y[j]-x[i]*y[i],a21=x[k]-x[i],a22=y[k]-y[i],r2=x[k]*y[k]-x[i]*y[i]; ld d=a11*a22-a12*a21; if(fabsl(d)<1e-9L) continue;
    ld A=(r1*a22-a12*r2)/d,B=(a11*r2-r1*a21)/d,C=x[i]*y[i]-A*x[i]-B*y[i]; if(fabsl(A*B+C)<1e-9L) continue; // degenerate: product of two axis-parallel lines
    int cnt=0; ld sc=1+fabsl(A)+fabsl(B)+fabsl(C); for(int q=0;q<n;q++) if(fabsl(x[q]*y[q]-A*x[q]-B*y[q]-C)<1e-15L*sc) cnt++; if(cnt>best) best=cnt; }
  printf("hyperbolas (t-B)(s-A)=C+AB, L=%d: max number of points %d ; L^0.7=%.2Lf\n",L,best,powl(L,0.7L)); }
  else {
  #pragma omp parallel for schedule(dynamic) reduction(max:best)
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) for(int k=j+1;k<n;k++) for(int l=k+1;l<n;l++) for(int m=l+1;m<n;m++){
    int id[5]={i,j,k,l,m}; ld M[5][6]; for(int r=0;r<5;r++){ld X=x[id[r]],Y=y[id[r]]; M[r][0]=X*X;M[r][1]=X*Y;M[r][2]=Y*Y;M[r][3]=X;M[r][4]=Y;M[r][5]=1;}
    ld v[6]; if(!gauss(M,v)) continue; ld D=v[0]*(v[2]*v[5]-v[4]*v[4]/4)-v[1]/2*(v[1]/2*v[5]-v[4]*v[3]/4)+v[3]/2*(v[1]*v[4]/4-v[2]*v[3]/2); if(fabsl(D)<1e-9L) continue;
    int cnt=0; for(int q=0;q<n;q++) if(fabsl(v[0]*x[q]*x[q]+v[1]*x[q]*y[q]+v[2]*y[q]*y[q]+v[3]*x[q]+v[4]*y[q]+v[5])<1e-14L) cnt++; if(cnt>best) best=cnt; }
  printf("non-degenerate conics through 5 points, L=%d: max number of points %d ; L^0.7=%.2Lf\n",L,best,powl(L,0.7L)); }
  return 0; }
