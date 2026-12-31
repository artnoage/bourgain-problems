// Test of (21.13) for j=3 and of (21.16) for p=1,2,3 (audit of Part 4, part C): full enumeration over sextuples with |indices|<=R.
// T_1: sextic monomials (harmonic k in R_6, incl. k=0: monomials |v_l|^2|v_0|^4, the largest ones with harmonic 0),
// T_2 = brackets {T_1,T_1'}, T_3 = {T_2,T_1'} + {T_1,T_2'}.  threshold: critical 0<|k.J^L|<=tau r, natural |k.J^L|>tau r.
// Claim: for critical kappa  w <= C r^{mu-4} (j=3), w <= C r^{mu-2} (j=2).  One-sided: also w_2, w_2' <= C, w_3 <= C r^{-1}, w_3' <= C r^{-2} for all harmonics.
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
struct S1{int p[3],m[3]; double val,PP; u64 vm;};
struct T2{short p[6],m[6]; int np; double val,w,Xj; u64 vm; int i,j;}; // np = number of plus indices (6 or 5)
struct Tr{int s,t,a,b,c;};
int main(int argc,char**argv){
  double B=atof(argv[1]); P=strtoull(argv[2],0,10); u64 beta=strtoull(argv[3],0,10); int R=atoi(argv[4]); int one=atoi(argv[5]); double mu=atof(argv[6]); double tau=atof(argv[7]); int Lmin=atoi(argv[8]);
  double lB=log(B); u64 binv=powm(beta,P-2); vector<u64> pw(R+2); pw[0]=1; for(int i=1;i<=R+1;i++) pw[i]=mulm(pw[i-1],binv);
  vector<Tr> tr; for(int a=-R;a<=R;a++)for(int b=a;b<=R;b++)for(int c=b;c<=R;c++) tr.push_back({a+b+c,a*a+b*b+c*c,a,b,c});
  sort(tr.begin(),tr.end(),[](const Tr&x,const Tr&y){return x.s!=y.s?x.s<y.s:x.t<y.t;});
  vector<S1> base; for(size_t i=0;i<tr.size();){size_t j=i;while(j<tr.size()&&tr[j].s==tr[i].s&&tr[j].t==tr[i].t)j++; for(size_t p=i;p<j;p++)for(size_t q=i;q<j;q++)if(p!=q){int A[3]={tr[p].a,tr[p].b,tr[p].c},C[3]={tr[q].a,tr[q].b,tr[q].c};bool d=true;for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(A[x]==C[y])d=false; if(d){S1 s; for(int x=0;x<3;x++){s.p[x]=A[x];s.m[x]=C[x];} base.push_back(s);} } i=j;}
  int n0=base.size(); for(int l=-R;l<=R;l++){S1 s; s.p[0]=l;s.p[1]=s.p[2]=0;s.m[0]=l;s.m[1]=s.m[2]=0; base.push_back(s);} int n=base.size();
  printf("B=%.6f R=%d one=%d mu=%.2f tau=%.1f |R_6|=%d\n",B,R,one,mu,tau,n0);
  for(int L=Lmin;L<=R;L++){
    double r=exp(-lB*L); vector<double> J(2*R+1),b(2*R+1); vector<u64> Jm(2*R+1); for(int q=-R;q<=R;q++){bool in=(abs(q)<=L)&&!(one&&q<0); J[q+R]=in?exp(-lB*abs(q)):0; double Jf=(one&&q<0)?0:exp(-lB*abs(q)); b[q+R]=sqrt(Jf+r); Jm[q+R]=in?pw[abs(q)]:0;}
    vector<S1> s=base; for(auto&x:s){double v=0;u64 m=0;double p=1;for(int z=0;z<3;z++){v+=J[x.p[z]+R]-J[x.m[z]+R];m=addm(m,Jm[x.p[z]+R]);u64 t=Jm[x.m[z]+R];m=addm(m,t?P-t:0);p*=b[x.p[z]+R]*b[x.m[z]+R];} if(m==0)v=0; x.val=v;x.vm=m;x.PP=p;}
    sort(s.begin(),s.end(),[](const S1&x,const S1&y){return x.val<y.val;}); vector<double> sv(n); for(int i=0;i<n;i++)sv[i]=s[i].val; double thr=tau*r*(1+1e-9);
    vector<T2> t2; double w1=0,w1p=0,w2=0,w2p=0,crit2=0,crit1=0; for(int i=0;i<n;i++){w1=max(w1,s[i].PP); if(fabs(s[i].val)>thr) w1p=max(w1p,s[i].PP/fabs(s[i].val)); else if(s[i].vm!=0) crit1=max(crit1,s[i].PP*pow(r,-mu));}
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){ double X=fabs(s[j].val); if(!(X>thr))continue; T2 t; t.i=i;t.j=j; t.vm=addm(s[i].vm,s[j].vm); t.val=t.vm==0?0:s[i].val+s[j].val; t.Xj=X; t.np=6; for(int z=0;z<3;z++){t.p[z]=s[i].p[z];t.m[z]=s[i].m[z];t.p[3+z]=s[j].p[z];t.m[3+z]=s[j].m[z];} t.w=s[i].PP*s[j].PP/(X*X); t2.push_back(t); w2=max(w2,t.w); if(fabs(t.val)>thr)w2p=max(w2p,t.w/fabs(t.val));
      // contractions
      int seen[6],ns=0; for(int x=0;x<3;x++)for(int y=0;y<3;y++){ for(int side=0;side<2;side++){ int l; if(side==0){ if(s[i].p[x]!=s[j].m[y])continue; l=s[i].p[x];} else { if(s[i].m[x]!=s[j].p[y])continue; l=s[i].m[x];} int code=2*l+side; bool dup=false; for(int z=0;z<ns;z++)if(seen[z]==code)dup=true; if(dup)continue; seen[ns++]=code; T2 c=t; c.np=5; int a=0,d=0; bool rp=false,rm=false; for(int z=0;z<6;z++){ if(!rp&&t.p[z]==l){rp=true;} else c.p[a++]=t.p[z]; if(!rm&&t.m[z]==l){rm=true;} else c.m[d++]=t.m[z]; } c.w=s[i].PP*s[j].PP/(b[l+R]*b[l+R]*X); t2.push_back(c);} }
    }
    for(auto&t:t2) if(t.vm!=0&&fabs(t.val)<=thr) crit2=max(crit2,t.w*pow(r,2-mu));
    double A1=0,A2=0,A3=0,A4=0,W3=0,W3p=0; long long cnt=0;
    #pragma omp parallel
    { double a1=0,a2=0,a3=0,a4=0,w3=0,w3p=0; long long c=0;
      #pragma omp for schedule(dynamic,512)
      for(size_t q=0;q<t2.size();q++){ const T2&t=t2[q]; bool nat2=fabs(t.val)>thr; double Xk=fabs(t.val);
        if(one&&t.np==6){ // all harmonics: suprema w_3, w_3'
          for(int z=0;z<n;z++){ double X3=fabs(s[z].val); u64 vm=addm(t.vm,s[z].vm); double k=vm==0?0:fabs(t.val+s[z].val); double w=0; if(X3>thr) w=max(w,t.w*s[z].PP/X3*max(1/X3,1/t.Xj)); if(nat2) w=max(w,s[z].PP*t.w/Xk*max(1/Xk,1/t.Xj)); w3=max(w3,w); if(k>thr) w3p=max(w3p,w/k); } }
        double lo=-t.val-thr,hi=-t.val+thr; int st=lower_bound(sv.begin(),sv.end(),lo)-sv.begin();
        for(int z=st;z<n&&sv[z]<=hi;z++){ if(addm(t.vm,s[z].vm)==0)continue; double X3=fabs(s[z].val); bool nat3=X3>thr; if(!nat3&&!nat2)continue; c++;
          if(nat3) a1=max(a1,t.w*s[z].PP/X3*max(1/X3,1/t.Xj)); if(nat2) a2=max(a2,s[z].PP*t.w/Xk*max(1/Xk,1/t.Xj));
          double bl=1e99; for(int x=0;x<t.np;x++)for(int y=0;y<3;y++){ if(t.p[x]==s[z].m[y]) bl=min(bl,b[t.p[x]+R]); if(t.m[x]==s[z].p[y]) bl=min(bl,b[t.m[x]+R]); }
          if(bl<1e98){ if(nat3) a3=max(a3,t.w*s[z].PP/(X3*bl*bl)); if(nat2) a4=max(a4,s[z].PP*t.w/(Xk*bl*bl)); } } }
      #pragma omp critical
      {cnt+=c;A1=max(A1,a1);A2=max(A2,a2);A3=max(A3,a3);A4=max(A4,a4);W3=max(W3,w3);W3p=max(W3p,w3p);} }
    double f=pow(r,4-mu); printf(" L=%2d |T2|=%zu crit triples=%lld | j=1 %.3g | j=2 %.3g | j=3: {T2,T1'} %.3g {T1,T2'} %.3g contr %.3g %.3g",L,t2.size(),cnt,crit1,crit2,A1*f,A2*f,A3*f,A4*f); if(one) printf(" | w1 %.3g w1' %.3g w2 %.3g w2' %.3g w3*r %.3g w3'*r^2 %.3g",w1,w1p,w2,w2p,W3*r,W3p*r*r); printf("\n"); fflush(stdout);
  }
}
