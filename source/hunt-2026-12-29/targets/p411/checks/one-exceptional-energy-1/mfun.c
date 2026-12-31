/* m(z;y) = lim (1/n) d/dz log P_{[1,n]}(x+iy,z) = (1/n) sum r_j'/r_j, r_{j+1} = z-v(x+iy+j om)-1/r_j, r'_{j+1} = 1+r'_j/r_j^2;
   L(z;y) = (1/n) sum log|r_j|.  usage: mfun n x y K c1 s1 .. cK sK  zr zi      (Auditor 1; numerical test, not a proof) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
int main(int argc,char**argv){
  long n=atol(argv[1]); double x=atof(argv[2]),y=atof(argv[3]); int K=atoi(argv[4]); double c[8],s[8]; int p=5;
  for(int k=0;k<K;k++){c[k]=atof(argv[p++]);s[k]=atof(argv[p++]);}
  double zr=atof(argv[p++]),zi=atof(argv[p++]); double complex z=zr+I*zi,r=1e30,dr=0; double complex S=0; double Lsum=0;
  const double tp=6.283185307179586476925286766559; long double om=(sqrtl(5.0L)-1)/2; long burn=1000;
  for(long j=-burn;j<n;j++){
    long double t0=(long double)x+j*om; t0-=floorl(t0);
    double complex w=cexp(I*tp*((double)t0+I*y)),wi=1/w,pw=1,pwi=1,v=0;
    for(int k=0;k<K;k++){pw*=w;pwi*=wi;v+=c[k]*(pw+pwi)/2+s[k]*(pw-pwi)/(2*I);}
    double complex rn=z-v-1/r,drn=1+dr/(r*r); r=rn;dr=drn;
    if(j>=0){S+=dr/r;Lsum+=log(cabs(r));}
  }
  S/=n; printf("%.12g %.12g %.12g\n",creal(S),cimag(S),Lsum/n); return 0;
}
