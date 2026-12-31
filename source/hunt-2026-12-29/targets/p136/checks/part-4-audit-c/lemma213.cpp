// Independent test of Lemma 21.3 (all scales L, exact zero tests) -- audit of Part 4, part C.
// For every k in R_6 (3 plus, 3 minus, disjoint, equal sums, equal sums of squares), |indices|<=R,
// and for every relevant scale L (L in {|q_i|}; between two consecutive moduli x is constant and Pi is decreasing in L,
// so these L are the worst ones), compute
//    x = |k.J^L|, J_n = B^{-|n|} (symmetric) or B^{-n} (n>=0) (one-sided), r = B^{-L}, b_q^2 = J_q + r.
// Zero tests: modulo a 61-bit prime with a root beta of the minimal polynomial of B.
// Output: for mu given: max over k,L of log_B( Pi / x^mu ), in bins of m; and the inf of log Pi / log x for large m.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <omp.h>
using namespace std;
typedef unsigned __int128 u128; typedef uint64_t u64; typedef int64_t i64;
static u64 P; static inline u64 mulm(u64 a,u64 b){return (u64)((u128)a*b%P);} static inline u64 addm(u64 a,u64 b){u64 c=a+b; return c>=P?c-P:c;}
u64 powm(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mulm(r,a);a=mulm(a,a);e>>=1;}return r;}
struct Tr{int t; short a,b,c;};
int main(int argc,char**argv){
  // args: B(double) P beta R onesided mu
  double B=atof(argv[1]); P=strtoull(argv[2],0,10); u64 beta=strtoull(argv[3],0,10); int R=atoi(argv[4]); int one=atoi(argv[5]); double mu=atof(argv[6]);
  double lB=log(B);
  u64 binv=powm(beta,P-2); vector<u64> pw(R+2); pw[0]=1; for(int i=1;i<=R+1;i++) pw[i]=mulm(pw[i-1],binv);
  vector<double> rp(R+2); for(int i=0;i<=R+1;i++) rp[i]=exp(-lB*i);
  vector<double> lg(R+2); for(int d=0;d<=R+1;d++) lg[d]=log1p(exp(-lB*d))/lB; // log_B(1+B^-d)
  const int NB=2000; int nb=R+1;
  vector<double> gmax(nb,-1e9); vector<vector<int>> garg(nb,vector<int>(8,0)); // by m
  double worstExp=1e9; vector<int> wa(8,0); long long total=0, cases=0; double maxIdx=-1e9; vector<int> ma(8,0);
  int s0= one? -3*R:0;
  #pragma omp parallel
  {
    vector<Tr> v; vector<double> lm(nb,-1e9); vector<vector<int>> la(nb,vector<int>(8,0)); double we=1e9; vector<int> wl(8,0); long long tot=0,cs=0; double mi=-1e9; vector<int> ml(8,0);
    #pragma omp for schedule(dynamic,1)
    for(int s=s0;s<=3*R;s++){
      v.clear();
      for(int a=-R;a<=R;a++) for(int b=a;b<=R;b++){int c=s-a-b; if(c<b) break; if(c>R) continue; v.push_back({a*a+b*b+c*c,(short)a,(short)b,(short)c});}
      sort(v.begin(),v.end(),[](const Tr&x,const Tr&y){return x.t<y.t;});
      size_t i=0; while(i<v.size()){ size_t j=i; while(j<v.size()&&v[j].t==v[i].t) j++;
        for(size_t p=i;p<j;p++) for(size_t q=p+1;q<j;q++){
          int A[3]={v[p].a,v[p].b,v[p].c},C[3]={v[q].a,v[q].b,v[q].c}; bool dis=true; for(int x=0;x<3&&dis;x++)for(int y=0;y<3;y++) if(A[x]==C[y]){dis=false;break;}
          if(!dis) continue; tot++;
          int idx[6]={A[0],A[1],A[2],C[0],C[1],C[2]}; int sg[6]={1,1,1,-1,-1,-1};
          int ord[6]={0,1,2,3,4,5}; sort(ord,ord+6,[&](int x,int y){return abs(idx[x])<abs(idx[y]);});
          // merged coefficients by modulus
          int mod[6],cf[6],nm=0; for(int z=0;z<6;z++){int o=ord[z]; int md=abs(idx[o]); int cc=(one&&idx[o]<0)?0:sg[o]; if(nm&&mod[nm-1]==md) cf[nm-1]+=cc; else {mod[nm]=md;cf[nm]=cc;nm++;}}
          for(int zl=0;zl<nm;zl++){ int L=mod[zl]; if(L<1) continue;
            // find m
            u64 S=0; int m=-1; int mz=-1; for(int z=0;z<=zl;z++){ if(cf[z]!=0){ if(S==0){m=mod[z];mz=z;} u64 term=pw[mod[z]]; int c=cf[z]; u64 ac=mulm(term,(u64)abs(c)); S= c>0? addm(S,ac): addm(S,ac?P-ac:0);} }
            if(m<0||S==0) continue; cs++;
            double x=0; for(int z=mz;z<=zl;z++) x+=cf[z]*rp[mod[z]-m]; x=fabs(x); double lx=-m+log(x)/lB; // log_B x
            double lP=0; double maxb=-1e9; for(int z=0;z<6;z++){int q=idx[z],aq=abs(q); double lb; if(one&&q<0) lb=-0.5*L; else { int mn=aq<L?aq:L; int d=aq<L?L-aq:aq-L; lb=-0.5*mn+0.5*lg[d]; } lP+=lb; if(2*lb-lx>maxb) maxb=2*lb-lx;}
            double val=lP-mu*lx; if(val>lm[m]){lm[m]=val; for(int z=0;z<6;z++) la[m][z]=idx[z]; la[m][6]=L; la[m][7]=m;}
            if(maxb>mi){mi=maxb; for(int z=0;z<6;z++) ml[z]=idx[z]; ml[6]=L; ml[7]=m;}
            if(m>=R/2){double e=lP/lx; if(e<we){we=e; for(int z=0;z<6;z++) wl[z]=idx[z]; wl[6]=L; wl[7]=m;}}
          }
        }
        i=j; }
    }
    #pragma omp critical
    { total+=tot; cases+=cs; for(int m=0;m<nb;m++) if(lm[m]>gmax[m]){gmax[m]=lm[m];garg[m]=la[m];} if(we<worstExp){worstExp=we;wa=wl;} if(mi>maxIdx){maxIdx=mi;ma=ml;} }
  }
  printf("B=%.9f R=%d onesided=%d mu=%.3f: sextuples=%lld (k,L)-cases=%lld\n",B,R,one,mu,total,cases);
  printf("  max over all of log_B(Pi/x^mu), by blocks of m (10 blocks): ");
  for(int bl=0;bl<10;bl++){double g=-1e9; for(int m=bl*nb/10;m<(bl+1)*nb/10;m++) g=max(g,gmax[m]); printf("%.2f ",g);} printf("\n");
  int bm=0; for(int m=0;m<nb;m++) if(gmax[m]>gmax[bm]) bm=m; printf("  overall max %.3f at m=%d k=+(%d,%d,%d)-(%d,%d,%d) L=%d\n",gmax[bm],bm,garg[bm][0],garg[bm][1],garg[bm][2],garg[bm][3],garg[bm][4],garg[bm][5],garg[bm][6]);
  printf("  min of log Pi/log x for m>=R/2: %.4f at +(%d,%d,%d)-(%d,%d,%d) L=%d m=%d\n",worstExp,wa[0],wa[1],wa[2],wa[3],wa[4],wa[5],wa[6],wa[7]);
  printf("  max over k,L,q of log_B(b_q^2/x) = %.3f at +(%d,%d,%d)-(%d,%d,%d) L=%d m=%d\n",maxIdx,ma[0],ma[1],ma[2],ma[3],ma[4],ma[5],ma[6],ma[7]);
}
