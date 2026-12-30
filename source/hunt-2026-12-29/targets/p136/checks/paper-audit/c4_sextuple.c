// Lemma 4.1: exhaustive check. For given L: all resonant sextuples with a surviving index l, |l|>L, have >=3 indices of modulus > L1.
// If at most two indices exceed L1 then four indices are <= L1; enumerate directly: choose l (|l|>L, |l|<=5*Lbig) etc.
// Direct exhaustive enumeration over all sextuples with indices |.|<=R.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){int L=atoi(v[1]),R=atoi(v[2]);double L1=sqrt(L+1.0)-1;long bad=0,cnt=0;int mincount=9;
 for(int a=-R;a<=R;a++)for(int b=a;b<=R;b++)for(int d=b;d<=R;d++){int s=a+b+d,q=a*a+b*b+d*d;
  for(int e=-R;e<=R;e++)for(int f=e;f<=R;f++){int g=s-e-f;if(g<f||g>R)continue;if(e*e+f*f+g*g!=q)continue;
   int n[3]={a,b,d},m[3]={e,f,g};int six[6]={a,b,d,e,f,g};int hit=0;
   for(int i=0;i<6;i++){int l=six[i];if(abs(l)<=L)continue;int k=0;for(int j=0;j<3;j++)k+=(m[j]==l)-(n[j]==l);if(k)hit=1;}
   if(!hit)continue;cnt++;int big=0;for(int i=0;i<6;i++)if(abs(six[i])>L1)big++;if(big<mincount)mincount=big;if(big<3)bad++;}}
 printf("L=%d R=%d L1=%.3f: %ld sextuples with surviving index > L, violations %ld, min number of indices > L1: %d\n",L,R,L1,cnt,bad,mincount);}
