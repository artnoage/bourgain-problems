// Test of (21.13) for j=2 (audit of Part 4, part C): all terms of {s,s'} with s, s'_0 monomials of h_1 (six indices),
// harmonics k1 (in R_6\0), k2 in R^natural, kappa=k1+k2 critical.  K=12 (N=2).
//   no contraction: w = P1 P2 / X^2 ;  contraction at l: w = P1 P2 /(b_l^2 X),  X=|k2.J^L|.
// Claim: w <= C r^{mu-2}: symmetric mu=2 or 9/5, one-sided mu=3.   Also (21.15): P1P2 <= C r X. Also w_2, w_2' <= C (one-sided).
// J_n = B^{-|n|}, r = C1 B^{-L}; zero test modulo prime.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <omp.h>
using namespace std; typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 P; static inline u64 mulm(u64 a,u64 b){return (u64)((u128)a*b%P);} static inline u64 addm(u64 a,u64 b){u64 c=a+b; return c>=P?c-P:c;}
u64 powm(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mulm(r,a);a=mulm(a,a);e>>=1;}return r;}
struct K6{int q[6];}; // q[0..2] plus, q[3..5] minus
struct Tr{int s,t,a,b,c;};
int main(int argc,char**argv){
  double B=atof(argv[1]); P=strtoull(argv[2],0,10); u64 beta=strtoull(argv[3],0,10); int R=atoi(argv[4]); int one=atoi(argv[5]); double mu=atof(argv[6]); double C1=argc>7?atof(argv[7]):1.0; int Lmin=argc>8?atoi(argv[8]):4;
  double K=12; double lB=log(B); u64 binv=powm(beta,P-2); vector<u64> pw(R+2); pw[0]=1; for(int i=1;i<=R+1;i++) pw[i]=mulm(pw[i-1],binv);
  vector<Tr> tr; for(int a=-R;a<=R;a++)for(int b=a;b<=R;b++)for(int c=b;c<=R;c++) tr.push_back({a+b+c,a*a+b*b+c*c,a,b,c});
  sort(tr.begin(),tr.end(),[](const Tr&x,const Tr&y){return x.s!=y.s?x.s<y.s:x.t<y.t;});
  vector<K6> ks; for(size_t i=0;i<tr.size();){size_t j=i;while(j<tr.size()&&tr[j].s==tr[i].s&&tr[j].t==tr[i].t)j++; for(size_t p=i;p<j;p++)for(size_t q=i;q<j;q++)if(p!=q){int A[3]={tr[p].a,tr[p].b,tr[p].c},C[3]={tr[q].a,tr[q].b,tr[q].c};bool d=true;for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(A[x]==C[y])d=false; if(d)ks.push_back({{A[0],A[1],A[2],C[0],C[1],C[2]}});} i=j;}
  int n=ks.size(); printf("B=%.6f R=%d one=%d mu=%.2f C1=%.2f |R_6|=%d\n",B,R,one,mu,C1,n);
  for(int L=Lmin;L<=R;L++){
    double r=C1*exp(-lB*L); vector<double> J(2*R+1),b(2*R+1); vector<u64> Jm(2*R+1); for(int q=-R;q<=R;q++){bool in=(abs(q)<=L)&&!(one&&q<0); J[q+R]=in?exp(-lB*abs(q)):0; double Jf=(one&&q<0)?0:exp(-lB*abs(q)); b[q+R]=sqrt(Jf+r); Jm[q+R]=in?pw[abs(q)]:0;}
    vector<double> val(n),PP(n); vector<u64> vm(n); for(int i=0;i<n;i++){double s=0;u64 m=0;double p=1;for(int z=0;z<6;z++){int q=ks[i].q[z]; if(z<3){s+=J[q+R];m=addm(m,Jm[q+R]);}else{s-=J[q+R];m=addm(m,Jm[q+R]?P-Jm[q+R]:0);} p*=b[q+R];} val[i]=s;vm[i]=m;PP[i]=p; if(m==0)val[i]=0;}
    vector<int> ord(n); for(int i=0;i<n;i++)ord[i]=i; sort(ord.begin(),ord.end(),[&](int x,int y){return val[x]<val[y];}); vector<double> sv(n); for(int i=0;i<n;i++)sv[i]=val[ord[i]];
    double M0=0,M1=0,M15=0,W2p=0; int a0[2]={0,0},a1[3]={0,0,0}; long long cnt=0;
    #pragma omp parallel
    { double m0=0,m1=0,m15=0; int b0[2]={0,0},b1[3]={0,0,0}; long long c=0;
      #pragma omp for schedule(dynamic,64)
      for(int i=0;i<n;i++){ // k1=i
        double lo=-val[i]-2*K*r*(1+1e-12),hi=-val[i]+2*K*r*(1+1e-12); int s=lower_bound(sv.begin(),sv.end(),lo)-sv.begin();
        for(int t=s;t<n&&sv[t]<=hi;t++){int j=ord[t]; double X=fabs(val[j]); if(!(X>2*K*r)) continue; if(addm(vm[i],vm[j])==0) continue; c++;
          double pq=PP[i]*PP[j]; m15=max(m15,pq/(r*X)); double w0=pq/(X*X)*pow(r,2-mu); if(w0>m0){m0=w0;b0[0]=i;b0[1]=j;}
          for(int x=0;x<3;x++)for(int y=3;y<6;y++){ if(ks[i].q[x]==ks[j].q[y]){int l=ks[i].q[x]; double w1=pq/(b[l+R]*b[l+R]*X)*pow(r,2-mu); if(w1>m1){m1=w1;b1[0]=i;b1[1]=j;b1[2]=l;}} if(ks[i].q[y]==ks[j].q[x]){int l=ks[i].q[y]; double w1=pq/(b[l+R]*b[l+R]*X)*pow(r,2-mu); if(w1>m1){m1=w1;b1[0]=i;b1[1]=j;b1[2]=l;}} }
        }}
      #pragma omp critical
      {cnt+=c; if(m0>M0){M0=m0;a0[0]=b0[0];a0[1]=b0[1];} if(m1>M1){M1=m1;a1[0]=b1[0];a1[1]=b1[1];a1[2]=b1[2];} M15=max(M15,m15);} }
    auto pr=[&](int i){printf("+(%d,%d,%d)-(%d,%d,%d) ",ks[i].q[0],ks[i].q[1],ks[i].q[2],ks[i].q[3],ks[i].q[4],ks[i].q[5]);};
    printf(" L=%2d critical pairs=%lld  max w(no contr)/r^(mu-2)=%.4g  max w(contr)/r^(mu-2)=%.4g  max P1P2/(rX)=%.4g",L,cnt,M0,M1,M15); if(L==R||L%6==0){printf("  argmax: "); pr(a0[0]);pr(a0[1]); printf(" | "); pr(a1[0]);pr(a1[1]);printf("l=%d",a1[2]);} printf("\n"); fflush(stdout);
  }
}
