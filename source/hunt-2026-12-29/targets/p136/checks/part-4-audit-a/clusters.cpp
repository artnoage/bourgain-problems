// Tests of Lemma 20.1 and Lemma 20.2 (d=2), independent code.
// Part 1: graph with a FIXED Gamma: n~n' iff |n-n'|<=Gamma and |omega_n-omega_n'|<=Gamma. Lemma 20.1 bounds the length of
//         simple chains by C1*Gamma^p, so the number of points of a connected component of bounded degree must stay bounded
//         when the box grows. We print the largest component (number of points, diameter) which does not touch the boundary layer.
// Part 2: graph of Lemma 20.2 with exponent rho: |n-n'|+|omega_n-omega_n'| <= (|n|+|n'|)^rho; clusters by breadth first
//         search from random and from special points; print max diam/|n|^{1/2}.
#include <cstdio>
#include <cmath>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <queue>
#include <random>
#include <algorithm>
using namespace std;
typedef long long ll; typedef long double ld;
struct Form { ld a,b,c; const char* name; };          // omega = a n1^2 + b n1 n2 + c n2^2
static inline ld om(const Form&f, ll x, ll y){ return f.a*(ld)(x*x)+f.b*(ld)(x*y)+f.c*(ld)(y*y); }
int findp(vector<int>&p,int i){ while(p[i]!=i){p[i]=p[p[i]]; i=p[i];} return i; }

void part1(const Form&f, int R, double G){
  int W=2*R+1; vector<int>p(W*W); for(int i=0;i<W*W;i++)p[i]=i;
  int g=(int)floor(G); vector<pair<int,int>> st;
  for(int a=0;a<=g;a++)for(int b=-g;b<=g;b++){ if(a==0&&b<=0)continue; if(a*a+b*b<=G*G)st.push_back({a,b}); }
  for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++){ if((ll)x*x+(ll)y*y>(ll)R*R)continue;
    ld w=om(f,x,y);
    for(auto&s:st){ int u=x+s.first,v=y+s.second; if((ll)u*u+(ll)v*v>(ll)R*R)continue;
      if(fabsl(om(f,u,v)-w)<=G){ int i=findp(p,(x+R)*W+y+R), j=findp(p,(u+R)*W+v+R); if(i!=j)p[i]=j; } } }
  vector<int>cnt(W*W,0),x0(W*W,1<<30),x1(W*W,-(1<<30)),y0(W*W,1<<30),y1(W*W,-(1<<30));
  for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++){ if((ll)x*x+(ll)y*y>(ll)R*R)continue; int i=findp(p,(x+R)*W+y+R);
    cnt[i]++; x0[i]=min(x0[i],x);x1[i]=max(x1[i],x);y0[i]=min(y0[i],y);y1[i]=max(y1[i],y);}
  // components outside the ball around 0 of radius R/4 and also overall
  int best=0,bi=-1,far=0; double fd=0;
  for(int i=0;i<W*W;i++) if(cnt[i]){ if(cnt[i]>best){best=cnt[i];bi=i;}
     double cx=(x0[i]+x1[i])/2.0,cy=(y0[i]+y1[i])/2.0; if(cx*cx+cy*cy>R*R/16.0&&cnt[i]>far){far=cnt[i];}
     if(cx*cx+cy*cy>R*R/16.0) fd=max(fd,hypot((double)x1[i]-x0[i],(double)y1[i]-y0[i])); }
  printf("  %-10s Gamma %4.1f R %5d: largest component %6d points (bounding box %dx%d); largest one centred outside R/4: %d points, max diameter there %.0f\n",
    f.name,G,R,best,x1[bi]-x0[bi],y1[bi]-y0[bi],far,fd);
}
struct H{ size_t operator()(const pair<ll,ll>&p)const{ return (size_t)(p.first*1000003LL ^ (p.second*7919LL+0x9e3779b97f4a7c15LL)); } };
// cluster of (x,y); neighbours: for each shift s with |s|<=r solve |omega(n+s)-omega(n)|<=r : enumerates all shifts |s|<=r (r = (2|n|+..)^rho moderate)
double cluster(const Form&f, ll x, ll y, double rho, size_t&size, double &mx, size_t cap){
  unordered_set<pair<ll,ll>,H> seen; queue<pair<ll,ll>>q; q.push({x,y}); seen.insert({x,y}); double md=0;
  vector<pair<ll,ll>> pts;
  while(!q.empty()){ auto p=q.front(); q.pop(); pts.push_back(p); ld w=om(f,p.first,p.second); ld np=hypotl(p.first,p.second);
    ll g=(ll)ceil(pow((double)(2*np+pow(3*np+3,rho)),rho))+1;
    for(ll a=-g;a<=g;a++)for(ll b=-g;b<=g;b++){ if(!a&&!b)continue; ll u=p.first+a,v=p.second+b;
      ld lhs=hypotl(a,b)+fabsl(om(f,u,v)-w); if(lhs<=powl(np+hypotl(u,v),rho)){ if(seen.insert({u,v}).second){ q.push({u,v}); if(seen.size()>cap){size=seen.size();return -1;} } } } }
  size=pts.size(); 
  double n0=1e300; for(auto&p:pts) n0=min(n0,(double)hypotl(p.first,p.second));
  for(size_t i=0;i<pts.size();i++) for(size_t j=0;j<i;j++) md=max(md,(double)hypotl(pts[i].first-pts[j].first,pts[i].second-pts[j].second));
  mx=n0; return md;
}
int main(){
  ld th=cbrtl(2.0L);
  Form F[3]={{1,th,th*th,"DC"},{1,0,1,"square"},{1,2*sqrtl(2.0L),3,"sqrt2"}};
  printf("Part 1: fixed Gamma\n");
  for(auto&f:F) for(double G: {1.0,2.0,3.0,4.0,6.0}) for(int R: {100,300,900}) part1(f,R,G);
  printf("Part 2: clusters of Lemma 20.2 with exponent rho\n");
  mt19937_64 rng(7);
  for(auto&f:F) for(double rho: {0.125,0.25,0.3333,0.5}) for(ll X: {1000LL,30000LL,1000000LL}){
     if(rho>0.4&&X>100000) continue;
     double worst=0; size_t ws=0; ll wx=0,wy=0; int ntest=(rho>0.4?150:(rho>0.3&&X>100000?100:400)); int big=0;
     for(int t=0;t<ntest;t++){ ll x,y; uniform_real_distribution<double>U(0,1);
        if(t%2==0){ double r=X*(1+U(rng)),ph=2*M_PI*U(rng); x=llround(r*cos(ph)); y=llround(r*sin(ph)); }
        else { // special points: nearly G-orthogonal to a short lattice vector s: G n ~ perpendicular to s
          ll a=(ll)(rng()%7)-3,b=(ll)(rng()%7)-3; if(!a&&!b)a=1; ld ga=f.a*a+f.b/2*b, gb=f.b/2*a+f.c*b; // G s
          ld r=X*(1+U(rng)); ld no=hypotl(ga,gb); x=llroundl(-gb/no*r); y=llroundl(ga/no*r); }
        size_t sz; double n0; double md=cluster(f,x,y,rho,sz,n0,20000); if(md<0){big++;continue;} if(md/sqrt(n0)>worst){worst=md/sqrt(n0);ws=sz;wx=x;wy=y;} }
     printf("  %-8s rho %.3f |n|~%8lld: max diam/|n|^(1/2) = %.3f (cluster with %zu points at (%lld,%lld)), clusters with more than 20000 points: %d of %d\n",f.name,rho,X,worst,ws,wx,wy,big,ntest); fflush(stdout);
  }
}
