// Lemma 20.9 in d=3.  G = sum_sigma c_sigma sigma(theta^{i+j}), theta^3+theta^2-2 theta-1=0 (totally real cubic field K,
// theta=2cos(2 pi/7)), c_sigma>0 linearly independent over K: then tr(GS)=0 iff sum S_ij theta^{i+j}=0 in K, G satisfies (A1),
// and the resonant sextuples are the solutions of sum +-x_i=0, sum +-x_i^2=0 in Z[theta]=Z^3.
// All sextuples with opposite signs of q1,q2, no cancellation, q3..q6 in the box [-b0,b0]^3 are enumerated by
// 2 alpha q1 = T + alpha^2 (exact integer arithmetic).  Output: max x / b^4 (Euclidean norms in Z^3).
#include <cstdio>
#include <cmath>
#include <vector>
#include <array>
#include <cstdlib>
#include <algorithm>
typedef long long ll; typedef std::array<ll,3> V;
static V mul(const V&a,const V&b){ // basis 1,t,t^2 ; t^3=-t^2+2t+1 ; t^4=-t^3+2t^2+t = 3t^2 - t -1
  ll c0=a[0]*b[0],c1=a[0]*b[1]+a[1]*b[0],c2=a[0]*b[2]+a[1]*b[1]+a[2]*b[0],c3=a[1]*b[2]+a[2]*b[1],c4=a[2]*b[2];
  return {c0+c3-c4, c1+2*c3-c4, c2-c3+3*c4};
}
static V add(const V&a,const V&b){return {a[0]+b[0],a[1]+b[1],a[2]+b[2]};}
static V sub(const V&a,const V&b){return {a[0]-b[0],a[1]-b[1],a[2]-b[2]};}
static ll n2(const V&a){return a[0]*a[0]+a[1]*a[1]+a[2]*a[2];}
int main(int argc,char**argv){
  int b0=argc>1?atoi(argv[1]):1;
  std::vector<V> box; for(int a=-b0;a<=b0;a++)for(int b=-b0;b<=b0;b++)for(int c=-b0;c<=b0;c++)box.push_back({a,b,c});
  struct P{V p,q,s,sq;}; std::vector<P> pr;
  for(size_t i=0;i<box.size();i++)for(size_t j=i;j<box.size();j++)pr.push_back({box[i],box[j],add(box[i],box[j]),add(mul(box[i],box[i]),mul(box[j],box[j]))});
  double best=0; ll cnt=0; V B[6];
  std::vector<double> mx(3*b0*b0+1,0);
  for(auto&u:pr)for(auto&w:pr){
    if(u.p==w.p||u.p==w.q||u.q==w.p||u.q==w.q)continue;
    V al=sub(w.s,u.s); if(al[0]==0&&al[1]==0&&al[2]==0)continue;
    V T=sub(w.sq,u.sq); V R=add(T,mul(al,al));           // 2 al q1 = R
    // matrix of multiplication by al
    V c0=mul(al,{1,0,0}),c1=mul(al,{0,1,0}),c2=mul(al,{0,0,1});
    ll det=c0[0]*(c1[1]*c2[2]-c2[1]*c1[2])-c1[0]*(c0[1]*c2[2]-c2[1]*c0[2])+c2[0]*(c0[1]*c1[2]-c1[1]*c0[2]);
    if(det==0){printf("det 0 !\n");return 1;}
    ll x0=R[0]*(c1[1]*c2[2]-c2[1]*c1[2])-c1[0]*(R[1]*c2[2]-c2[1]*R[2])+c2[0]*(R[1]*c1[2]-c1[1]*R[2]);
    ll x1=c0[0]*(R[1]*c2[2]-c2[1]*R[2])-R[0]*(c0[1]*c2[2]-c2[1]*c0[2])+c2[0]*(c0[1]*R[2]-R[1]*c0[2]);
    ll x2=c0[0]*(c1[1]*R[2]-R[1]*c1[2])-c1[0]*(c0[1]*R[2]-R[1]*c0[2])+R[0]*(c0[1]*c1[2]-c1[1]*c0[2]);
    ll D=2*det; if(x0%D||x1%D||x2%D)continue;
    V q1={x0/D,x1/D,x2/D},q2=sub(q1,al);
    if(q1==w.p||q1==w.q||q2==u.p||q2==u.q)continue;
    ll rest=std::max(std::max(n2(u.p),n2(u.q)),std::max(n2(w.p),n2(w.q)));
    if(std::min(n2(q1),n2(q2))<rest)continue;
    double x=sqrt((double)std::max(n2(q1),n2(q2))); cnt++;
    if(x>mx[rest])mx[rest]=x;
    double v=x/((double)rest*rest);
    if(v>best){best=v;B[0]=q1;B[1]=q2;B[2]=u.p;B[3]=u.q;B[4]=w.p;B[5]=w.q;}
  }
  printf("b0=%d sextuples %lld  max x/b^4 = %.3f at",b0,cnt,best); for(int i=0;i<6;i++)printf(" (%lld,%lld,%lld)",B[i][0],B[i][1],B[i][2]); printf("\n");
  for(size_t i=1;i<mx.size();i++)if(mx[i]>0)printf(" b^2=%zu: max x=%.1f (x/b^4=%.2f)\n",i,mx[i],mx[i]/(double)(i*i));
}
