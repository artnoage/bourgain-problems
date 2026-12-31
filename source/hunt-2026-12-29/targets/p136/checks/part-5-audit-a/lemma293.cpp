// Lemma 29.3, inequality (29.5): growth test in x for fixed small y, with real clusters (graph |n-n'|+|om_n-om_n'| <= (|n|+|n'|)^rho), float128.
// G = [[1,t/2],[t/2,t^2]], t=2^{1/3}: (DC) with tau=2. s=5 (2s >= 4 tau+1). For every pattern (positions of the two large indices, small others) the large index P is chosen
// among many to make |Omega|, |Omega_1| or |Omega_2| as small as possible. Printed: max |Delta/Omega| / x^{2s-rho} for the cluster weights and for the weights om_n^s (control).
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <cmath>
#include <array>
#include <random>
#include <omp.h>
typedef __float128 Q; typedef long long L; typedef std::array<L,2> V;
static Q g11,g12,g22; static double RHO; static int s=5; static Q TH=0.5Q;
static Q om(const V&a){Q x=a[0],y=a[1];return g11*x*x+2*g12*x*y+g22*y*y;}
static Q md(const V&a){Q x=a[0],y=a[1];return sqrtq(x*x+y*y);}
static V add(const V&a,const V&b,int c=1){return {a[0]+c*b[0],a[1]+c*b[1]};}
static bool edge(const V&a,const V&b){return md(add(a,b,-1))+fabsq(om(a)-om(b))<=powq(md(a)+md(b),(Q)RHO);}
// neighbours of a: delta nearly orthogonal to Ga
static void neigh(const V&a,std::vector<V>&out){
  double R=pow(2.2*(double)md(a),RHO)+1; Q u=g11*a[0]+g12*a[1],v=g12*a[0]+g22*a[1]; bool sw=fabsq(u)<fabsq(v);
  L r=(L)R+1;
  if((double)md(a)<200){for(L i=-r;i<=r;i++)for(L j=-r;j<=r;j++)if(i||j){V b={a[0]+i,a[1]+j};if(edge(a,b))out.push_back(b);}return;}
  for(L t=-r;t<=r;t++){ // free coordinate t, the other one from |2<Ga,d>+om_d|<=R
    Q c=sw? -u*t/v : -v*t/u; double w=(R+4*R*R*1.0)/(2*(double)(sw?fabsq(v):fabsq(u)))+1; 
    for(L k=(L)floorq(c-(Q)w);k<=(L)ceilq(c+(Q)w);k++){ V d=sw?V{t,k}:V{k,t}; if(!d[0]&&!d[1])continue; V b=add(a,d); if(edge(a,b))out.push_back(b);} }
}
static Q ostar(const V&a,int*size=nullptr){ // max om over the cluster
  std::set<V> S; std::vector<V> st{a}; S.insert(a); Q m=om(a);
  while(!st.empty()){V b=st.back();st.pop_back();std::vector<V> o;neigh(b,o);for(auto&c:o)if(S.insert(c).second){st.push_back(c);Q x=om(c);if(x>m)m=x;} if(S.size()>20000)break;}
  if(size)*size=S.size(); return m;
}
static Q pw(Q x){Q r=1;for(int i=0;i<s;i++)r*=x;return r;}
struct W{ bool cl; std::map<V,Q>*memo; Q operator()(const V&a)const{ Q o; if(cl){auto it=memo->find(a); if(it==memo->end()){o=ostar(a);(*memo)[a]=o;}else o=it->second;} else o=om(a); return pw(o>TH?o:TH)-pw(TH);} };
int main(int argc,char**argv){
  RHO=atof(argv[1]); int Y2=atoi(argv[2]); int scan=atoi(argv[3]);
  Q t=cbrtq(2.0Q); g11=1;g12=t/2;g22=t*t;
  std::vector<V> sm; for(L i=-3;i<=3;i++)for(L j=-3;j<=3;j++)if(i*i+j*j<=Y2)sm.push_back({i,j});
  int sg[6]={1,1,1,-1,-1,-1}; // positions n1 n2 n3 m1 m2 m3
  for(int e=3;e<=(argc>4?atoi(argv[4]):10);e++){
    Q X=powq(10.0Q,(Q)e); std::vector<std::array<int,6>> pat; // [pos1,pos2,i,j,k,l]
    for(int p=0;p<6;p++)for(int q=p+1;q<6;q++){int n=sm.size();for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)for(int d=0;d<n;d++)pat.push_back({p,q,a,b,c,d});}
    double best[2]={0,0}; double bestcase[8]={0}; std::array<V,6> arg[2]; long cnt=0,used=0; double minO=1e99; long big=0;
    #pragma omp parallel
    { std::map<V,Q> memo; double lb[2]={0,0}; std::array<V,6> la[2]; std::mt19937_64 rng(1000*e+omp_get_thread_num()); long lc=0,lbig=0; double lm=1e99; double lcase[8]={0};
    #pragma omp for schedule(dynamic,16)
    for(size_t ip=0;ip<pat.size();ip++){ auto&pt=pat[ip]; if(Y2>=2&&(rng()%8))continue; int p=pt[0],q=pt[1]; std::array<V,6> z; int c=2; for(int i=0;i<6;i++)if(i!=p&&i!=q)z[i]=sm[pt[c++]];
      V rest={0,0}; for(int i=0;i<6;i++)if(i!=p&&i!=q)rest=add(rest,z[i],sg[i]);
      // sg[p] P + sg[q] P' + rest = 0
      auto setP=[&](const V&P){z[p]=P; V r=add(rest,P,sg[p]); z[q]={-sg[q]*r[0],-sg[q]*r[1]};};
      auto Oms=[&](Q&O,Q&O1,Q&O2,V&l){ l=add(add(z[0],z[1]),z[3],-1); O1=om(z[0])+om(z[1])-om(z[3])-om(l); O2=om(l)+om(z[2])-om(z[4])-om(z[5]); O=O1+O2;};
      std::vector<V> cand; 
      if(sg[p]==sg[q]){cand.push_back({(L)X,(L)(rng()%1000000)*(L)(X/1e6Q)});}
      else { // P' = P + rest*sg: delta fixed. choose P with smallest |Omega|, |Omega_1|, |Omega_2|
        V dl={sg[p]*rest[0],sg[p]*rest[1]}; // P'-P
        for(int mode=0;mode<3;mode++){ Q bv=1e30Q; V bp={0,0}; 
          // direction in which the chosen Omega depends linearly on P: use finite differences at P=0
          V l; Q o[3],o0,ox,oy; setP({0,0});Oms(o[0],o[1],o[2],l);o0=o[mode]; setP({1,0});Oms(o[0],o[1],o[2],l);ox=o[mode]-o0; setP({0,1});Oms(o[0],o[1],o[2],l);oy=o[mode]-o0; 
          setP({2,0});Oms(o[0],o[1],o[2],l); if(fabsq(o[mode]-o0-2*ox)>1e-20Q)continue; // not affine in P (then it is large)
          if(fabsq(ox)<1e-25Q&&fabsq(oy)<1e-25Q)continue;
          L st=(L)X+(L)(rng()%(unsigned long)(X/10+1));
          for(int k=0;k<scan;k++){ V P; if(fabsq(ox)>=fabsq(oy)){P[1]=st+k;P[0]=(L)rintq(-(o0+oy*P[1])/ox);}else{P[0]=st+k;P[1]=(L)rintq(-(o0+ox*P[0])/oy);} Q val=fabsq(o0+ox*P[0]+oy*P[1]); if(val>1e-22Q&&val<bv){bv=val;bp=P;} }
          if(bv<1e29Q)cand.push_back(bp); }
        // also a P with no special property
        cand.push_back({(L)X,(L)(rng()%1000000)*(L)(X/1e6Q)+1});
      }
      for(auto&P:cand){ setP(P); Q O,O1,O2;V l;Oms(O,O1,O2,l); if(fabsq(O)<1e-20Q)continue; 
        Q x=0,m[6];for(int i=0;i<6;i++){m[i]=md(z[i]);if(m[i]>x)x=m[i];} 
        bool tr1=(z[3]==z[0]||z[3]==z[1]),tr2=(z[2]==z[4]||z[2]==z[5]);
        for(int w=0;w<2;w++){ W wt{w==0,&memo}; Q w0=wt(z[0]),w1=wt(z[1]),w2=wt(z[2]),w3=wt(z[3]),w4=wt(z[4]),w5=wt(z[5]),wl=wt(l);
          Q g1=w0+w1-w3-wl,g2=wl+w2-w4-w5; Q D=(tr2?0:g2/O2)-(tr1?0:g1/O1); double R=(double)(fabsq(D/O)*powq(x,(Q)RHO-2*s)); 
          if(R>lb[w]){lb[w]=R;la[w]=z;} 
          if(w==0){ bool in1p=(p==0||p==1||p==3),in1q=(q==0||q==1||q==3); int cs= (in1p==in1q)?0:1; if(R>lcase[cs])lcase[cs]=R; }
        }
        lc++; double ao=(double)fabsq(O); if(ao<lm)lm=ao; }
      if(memo.size()>200000)memo.clear();
    }
    #pragma omp critical
    { for(int w=0;w<2;w++)if(lb[w]>best[w]){best[w]=lb[w];arg[w]=la[w];} for(int i=0;i<2;i++)bestcase[i]=std::max(bestcase[i],lcase[i]); cnt+=lc; if(lm<minO)minO=lm; }
    }
    printf("rho=%.3f |others|^2<=%d x~1e%d sextuples %ld min|Omega| %.2e  max R (clusters) %.4e [same quadruple %.3e, different %.3e]  max R (weights om^s) %.4e  arg:",RHO,Y2,e,cnt,minO,best[0],bestcase[0],bestcase[1],best[1]);
    for(auto&a:arg[0])printf(" (%lld,%lld)",a[0],a[1]); printf("\n"); fflush(stdout);
  }
}
