/* exact expected number of relations sum m_a a=0, m in {-2..2}^I, m!=0, by support size l and length L<=Lmax,
   for independent selection with probabilities q_a (a in I).  DP over the elements; state [l][L][sum].
   usage: relcount lo hi Lmax q_lo ... q_hi   ->  prints l L value  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]),LM=atoi(v[3]);int W=LM*hi; int w=2*W+1;
 double *q=malloc(sizeof(double)*(hi-lo+1));for(int i=lo;i<=hi;i++)if(scanf("%lf",&q[i-lo])!=1)return 1;
 size_t N=(size_t)(LM+1)*(LM+1)*w; double*f=calloc(N,8);
 #define F(l,L,s) f[((size_t)(l)*(LM+1)+(L))*w+(s)+W]
 F(0,0,0)=1; 
 for(int a=lo;a<=hi;a++){double qa=q[a-lo]; if(qa==0)continue;
  for(int l=LM-1;l>=0;l--)for(int L=LM-1;L>=l;L--){ /* go down in l: state l+1 is updated from state l of the previous element */
    if(L>2*l) continue;
    int S=L*a; if(S>W)S=W;
    double*src=&f[((size_t)l*(LM+1)+L)*w];
    for(int m=1;m<=2;m++){ if(L+m>LM)continue; double*dst=&f[((size_t)(l+1)*(LM+1)+L+m)*w];
      for(int s=-S;s<=S;s++){double x=src[s+W]; if(x!=0){x*=qa; int t=s+m*a; if(t<=W)dst[t+W]+=x; t=s-m*a; if(t>=-W)dst[t+W]+=x;}}}
  }}
 for(int l=1;l<=LM;l++)for(int L=l;L<=LM&&L<=2*l;L++)printf("%d %d %.17g\n",l,L,F(l,L,0));
 return 0;}
