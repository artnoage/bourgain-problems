/* Degree 4 part of the sum (D.19) on the circle, with the mode 0 and with abar_n = <n>^{-M}, b_n = <n>^{0.1} abar_n, A=1.
   s(w) = sum over ordered 4-tuples (2.5), k!=0, max |n_i| = w, of |Psi|/|D| * prod b_n^{1/2};
   s0(w) = the part of the tuples which contain the mode 0.
   Without the cancellation in Psi (sum of the absolute values of the weights) the same sum is printed as t(w).
   The powers are computed relative to <n>=w, so no overflow for large M.   Not a proof. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double jap(int n){ n=abs(n); return n<1?1:n; }
int main(int argc,char**argv){
  double M=atof(argv[1]); int ws[]={4,8,16,32,64,128,256,512}; 
  printf("M=%g\n",M);
  for(int iw=0;iw<8;iw++){
    int w=ws[iw]; double s=0,s0=0,t=0,t0=0;
    /* n1+n2=n3+n4 ; letters 1,2 : + , letters 3,4 : - */
    for(int n1=-w;n1<=w;n1++) for(int n2=-w;n2<=w;n2++) for(int n3=-w;n3<=w;n3++){
      int n4=n1+n2-n3; if(abs(n4)>w) continue;
      int mx=abs(n1); if(abs(n2)>mx)mx=abs(n2); if(abs(n3)>mx)mx=abs(n3); if(abs(n4)>mx)mx=abs(n4);
      if(mx!=w) continue;
      if((n1==n3&&n2==n4)||(n1==n4&&n2==n3)) continue;
      double l1=log(jap(n1)/w),l2=log(jap(n2)/w),l3=log(jap(n3)/w),l4=log(jap(n4)/w), lw=log((double)w);
      /* 1/abar_n = <n>^M = w^M e^{M l} ; prod b^{1/2} = w^{(0.1-M)*2} e^{(0.1-M)/2*(sum l)} */
      double e1=exp(M*l1),e2=exp(M*l2),e3=exp(M*l3),e4=exp(M*l4);
      double lp=(0.1-M)*0.5*(l1+l2+l3+l4)-M*lw+0.2*lw; /* w^M * w^{2(0.1-M)} = w^{-M+0.2} */
      double p=exp(lp);
      double D=fabs((double)n1*n1+(double)n2*n2-(double)n3*n3-(double)n4*n4);
      double psi=fabs(e3+e4-e1-e2), abs_=e1+e2+e3+e4;
      double v=psi/D*p, u=abs_/D*p; s+=v; t+=u;
      if(n1==0||n2==0||n3==0||n4==0){ s0+=v; t0+=u; }
    }
    printf("  w=%4d  w^1.5*s(w)=%.4f  (with the mode 0: %.4f)   without cancellation w^1.5*t(w)=%.4f (%.4f)\n",w,pow(w,1.5)*s,pow(w,1.5)*s0,pow(w,1.5)*t,pow(w,1.5)*t0);
  }
  return 0;
}
