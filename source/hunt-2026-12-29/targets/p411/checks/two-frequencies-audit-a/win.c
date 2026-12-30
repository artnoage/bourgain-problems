// maximal number of pairwise disjoint intervals B in [-M,M] with |B|L - log||M_B(x,e)|| >= T  (greedy by smallest right end point)
#include <math.h>
#include <stdlib.h>
int maxbad(const double*pot,int n,double e,double L,double T,int*endpts){
  // for every left end a find the smallest b such that [a,b] is bad; then greedy
  int*first=malloc(n*sizeof(int));
  for(int a=0;a<n;a++){ first[a]=n+5; double m00=1,m01=0,m10=0,m11=1,lg=0;
    for(int b=a;b<n;b++){ double c=e-pot[b]; double t0=c*m00-m10,t1=c*m01-m11; m10=m00;m11=m01;m00=t0;m01=t1;
      double s=fabs(m00)+fabs(m01)+fabs(m10)+fabs(m11); if(s>1e100||s<1e-100){m00/=s;m01/=s;m10/=s;m11/=s;lg+=log(s);}
      double p=m00*m00+m01*m01+m10*m10+m11*m11; double d=m00*m11-m01*m10; double q=sqrt(fmax(p*p-4*d*d,0)); double nr=0.5*log(0.5*(p+q))+lg;
      if((b-a+1)*L-nr>=T){first[a]=b;break;} } }
  // greedy
  int cnt=0,pos=0; while(pos<n){ int best=n+5,ba=-1; for(int a=pos;a<n;a++) if(first[a]<best){best=first[a];ba=a;} if(best>=n) break; if(endpts){endpts[2*cnt]=ba;endpts[2*cnt+1]=best;} cnt++; pos=best+1; }
  free(first); return cnt; }
