// Lemma 3.2, exact: (a) all quadruples |n|<=N; (b) r=4 exhaustively for w_1<=W, r=6,8,10 with random small letters, all signs.
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <random>
#include <vector>
typedef long long ll; typedef __int128 LL;
static ll A(ll x){return x<0?-x:x;} static ll br(ll x){return std::max<ll>(1,A(x));}
struct St{ll n=0,viol=0;double mn=1e9;};
static void test(std::vector<std::pair<ll,int>>&L,St&s){           // all letters given, momentum and charge already right
  int r=L.size(); ll D=0; ll w1=0; std::vector<ll> b;
  for(auto&x:L){D-=(ll)x.second*x.first*x.first; b.push_back(br(x.first));
    int k=0; for(auto&y:L) if(y.first==x.first)k-=y.second; if(k)w1=std::max(w1,br(x.first));}
  if(!w1)return; std::sort(b.rbegin(),b.rend()); ll w4=b[3];
  if((LL)64*r*r*w4*w4>w1)return;                                    // hypothesis of (b)
  s.n++; if(2*A(D)<w1)s.viol++; s.mn=std::min(s.mn,(double)A(D)/w1);
}
int main(){
  ll N=400,cnt=0,v=0; double lo=1e9;
  for(ll a=-N;a<=N;a++)for(ll b=a;b<=N;b++)for(ll c=-N;c<=N;c++){ll d=a+b-c; if(d<c||A(d)>N)continue; if((c==a&&d==b)||(c==b&&d==a))continue;
    ll D=A(a*a+b*b-c*c-d*d),w=std::max({br(a),br(b),br(c),br(d)}),m=std::min({br(a),br(b),br(c),br(d)}); cnt++;
    if(D<2||c==a||c==b||d==a||d==b)v++; if(8*D<w&&2*m<w)v++;}
  printf("(a) quadruples %lld violations %lld\n",cnt,v);
  St s4; for(ll n1=1024;n1<=4200;n1++)for(ll n4=-2;n4<=2;n4++)for(ll n2=-n1;n2<=n1;n2++)for(int sg=1;sg<8;sg++){
    int s2=sg&1?1:-1,s3=sg&2?1:-1,s4_=sg&4?1:-1; if(1+s2+s3+s4_)continue; ll n3=-s3*(n1+s2*n2+s4_*n4); if(A(n3)>n1)continue;
    std::vector<std::pair<ll,int>> L={{n1,1},{n2,s2},{n3,s3},{n4,s4_}}; test(L,s4);}
  printf("(b) r=4: cases %lld violations %lld min |D|/w1 %.4f\n",s4.n,s4.viol,s4.mn);
  std::mt19937_64 g(7); for(int r=6;r<=10;r+=2){St s; for(ll t=0;t<60000000;t++){
    ll w1=64*r*r*(1+(ll)(g()%40)); ll h=1; while(64LL*r*r*(h+1)*(h+1)<=w1)h++;
    std::vector<std::pair<ll,int>> L; int c=1; ll p=w1; L.push_back({w1,1}); for(int i=3;i<r;i++){ll x=(ll)(g()%(2*h+1))-h;int e=g()%2?1:-1;L.push_back({x,e});c+=e;p+=e*x;}
    int s2=g()%2?1:-1,s3=-c-s2; if(A(s3)!=1)continue; ll n2; int m=g()%4;
    if(m==0)n2=(ll)(g()%(2*w1+1))-w1; else if(m==1)n2=(ll)(g()%41)-20; else if(m==2)n2=(g()%2?w1:-w1)+(ll)(g()%41)-20; else n2=(g()%2?w1/2:-w1/2)+(ll)(g()%41)-20;
    ll n3=-s3*(p+s2*n2); L.push_back({n2,s2});L.push_back({n3,s3}); test(L,s);}
    printf("(b) r=%d: cases %lld violations %lld min |D|/w1 %.4f\n",r,s.n,s.viol,s.mn);}
}
