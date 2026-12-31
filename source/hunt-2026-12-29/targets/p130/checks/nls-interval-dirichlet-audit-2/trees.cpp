// Test A: random trees; exact integer check of the inequalities of Lemmas 3.3, 3.4 and 3.8.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef __int128 LL; typedef long double ld;
static mt19937_64 rng;
ll ri(ll a,ll b){return a+(ll)(rng()%(unsigned long long)(b-a+1));}
struct Let{ll n;int s;};
ll br(ll n){n=llabs(n);return n<1?1:n;}
ll logu(int maxbits){int b=ri(0,maxbits);return ri(0,(1LL<<b));}
const ll GAM=1024;
ld absl(LL x){return x<0?-(ld)x:(ld)x;}
LL Dv(const vector<Let>&l){LL d=0;for(auto&x:l)d-=(LL)x.s*x.n*x.n;return d;}
map<ll,int> kv(const vector<Let>&l){map<ll,int>k;for(auto&x:l)k[x.n]-=x.s;for(auto it=k.begin();it!=k.end();)if(!it->second)it=k.erase(it);else ++it;return k;}
ll w1(const map<ll,int>&k){ll m=0;for(auto&x:k)m=max(m,br(x.first));return m;}
ld W(const vector<Let>&l){auto k=kv(l);if(k.empty())return 1;vector<ll>a;for(auto&x:l)a.push_back(br(x.n));sort(a.rbegin(),a.rend());return max((ld)1,sqrtl((ld)w1(k))/(8*(ld)l.size()*a[3]));}
struct Vs{bool ex;ll i1,i2;bool has2;ld v1,v2,V1,V2;};
Vs vs(const vector<Let>&l){Vs r;map<ll,array<int,2>>c;for(auto&x:l)c[x.n][x.s>0]++;vector<ll>sp;for(auto&x:c)if(x.second[0]==1&&x.second[1]==1)sp.push_back(x.first);
 stable_sort(sp.begin(),sp.end(),[](ll a,ll b){return br(a)>br(b);});r.ex=!sp.empty();r.has2=sp.size()>1;r.V1=r.V2=1;r.i1=r.i2=0;r.v1=r.v2=1;if(!r.ex)return r;
 r.i1=sp[0];if(r.has2)r.i2=sp[1];ld v1=1,v2=1;for(auto&x:l){if(x.n!=r.i1)v1=max(v1,(ld)br(x.n));if(x.n!=r.i1&&!(r.has2&&x.n==r.i2))v2=max(v2,(ld)br(x.n));}
 r.v1=v1;r.v2=v2;r.V1=max((ld)1,br(r.i1)/v1);r.V2=max((ld)1,br(r.i1)/v2);return r;}
int inP(const vector<Let>&l){vector<Let>a=l;sort(a.begin(),a.end(),[](const Let&x,const Let&y){return br(x.n)>br(y.n);});
 LL q=(LL)a.size()*br(a[2].n);if((LL)llabs(a[1].n)<(LL)GAM*q*q)return -1;if(a[0].n==a[1].n&&a[0].s==-a[1].s)return -1;int i=0;while(((LL)1<<(i+1))<=q)i++;return i;}
int main(int argc,char**argv){rng.seed(atoi(argv[1]));ll N=atoll(argv[2]);
 ll cnt=0,c33=0,c34=0,c38=0,c38b=0,two=0,alt34a[2]={0,0},alt34b[3]={0,0,0},bad=0;ld m33=0,m38a=1e30L,m38b=1e30L,m34a=0,m34b=0;ll ytype[3]={0,0,0};ll failsS=0;
 for(ll it=0;it<N;it++){
  int n=ri(1,3);int V=n+1;vector<int>par(V,-1),deg(V,0);for(int v=1;v<V;v++){par[v]=ri(0,v-1);deg[v]++;deg[par[v]]++;}
  int root=ri(0,V-1);
  vector<int>lf(V);int r=0;for(int v=0;v<V;v++){int d=max(4,deg[v]+(deg[v]&1));if(ri(0,2)==0)d+=2;if(d<deg[v])d=deg[v];if(d&1)d++;lf[v]=d-deg[v];r+=lf[v];}
  if(r<4||r>14)continue;
  // leaves
  vector<Let>L;ll i1=logu(40)*(ri(0,1)?1:-1),i2;int t=ri(0,3);if(t==0)i2=logu(40)*(ri(0,1)?1:-1);else if(t==1)i2=i1+(ri(0,1)?1:-1)*logu(20);else if(t==2)i2=-i1+(ri(0,1)?1:-1)*logu(20);else i2=logu(18);
  bool usei2=ri(0,7)!=0;L.push_back({i1,1});L.push_back({i1,-1});if(usei2){L.push_back({i2,1});L.push_back({i2,-1});}
  int rest=r-L.size();if(rest<0||(rest&1))continue;
  int sb=ri(0,16);
  if(rest>0){ if(rest==2||ri(0,3)==0){for(int k=0;k<rest/2;k++){ll x=logu(sb)*(ri(0,1)?1:-1);L.push_back({x,1});L.push_back({x,-1});}}
   else{ll p=0;int c=0;for(int k=0;k<rest-1;k++){int s=k%2?1:-1;ll x=logu(sb)*(ri(0,1)?1:-1);if(ri(0,5)==0&&k<rest-2)x=(ri(0,1)?1:-1)*logu(38);L.push_back({x,s});p+=s*x;c+=s;}int s=-c;if(abs(s)!=1)continue;L.push_back({-p*s,s});}}
  // assignment: random permutation, biased
  shuffle(L.begin(),L.end(),rng);
  vector<vector<Let>>vx(V);int pos=0;for(int v=0;v<V;v++)for(int k=0;k<lf[v];k++)vx[v].push_back(L[pos++]);
  // edges: process v from V-1 to 1 (children have larger index)
  vector<ll>sq(V,0),sp(V,0);for(int v=0;v<V;v++)for(auto&x:vx[v]){sq[v]+=x.s;sp[v]+=x.s*x.n;}
  bool ok=true;for(int v=V-1;v>=1;v--){ll q=sq[v],p=sp[v];if(llabs(q)!=1){ok=false;break;}
   // branch below v has charge q, momentum p; the letter at the parent has the same charge and momentum
   Let c{p*q,(int)q};vx[par[v]].push_back(c);vx[v].push_back({c.n,-c.s});sq[par[v]]+=q;sp[par[v]]+=p;}
  if(!ok)continue;
  ld R=0;for(auto&x:vx)R+=x.size();
  cnt++;
  // Lemma 3.3
  ld Wl=W(L),Wm=1;for(auto&x:vx)Wm=max(Wm,W(x));c33++;m33=max(m33,Wl/(R*R*Wm));if(Wl>R*R*Wm*1.0000001L){bad++;printf("Lemma 3.3 violated\n");}
  // Lemma 3.8
  bool all=true;int idx=-2;for(int v=0;v<V;v++)if(v!=root){int i=inP(vx[v]);if(i<0||(idx!=-2&&i!=idx)){all=false;break;}idx=i;}
  Vs s=vs(L);
  if(all&&s.ex){c38++;ld ti=powl(2,idx);m38a=min(m38a,s.v1*R*R/ti);if(s.v1*R*R<ti){bad++;printf("Lemma 3.8(a) violated\n");}
   if(s.v2*2*R*R<ti){c38b++;bool f=false;if(s.has2){ld y[3]={(ld)br(s.i1),(ld)br(s.i2),(ld)llabs(llabs(s.i1)-llabs(s.i2))};for(int k=0;k<3;k++)if(y[k]<=ti&&ti<=2*R*y[k]){f=true;ytype[k]++;}
      if(!(y[0]<=ti&&ti<=2*R*y[0])&&!(y[1]<=ti&&ti<=2*R*y[1]))two++;}
    if(!f){bad++;printf("Lemma 3.8(b) violated\n");}}}
  // Lemma 3.4
  bool gb=true;vector<int>good(V,0);for(int v=0;v<V&&gb;v++)if(v!=root){auto k=kv(vx[v]);if(k.empty()){gb=false;break;}ld D=absl(Dv(vx[v]));ld w=w1(k);if(8*D>=w)good[v]=1;bool bd=vx[v].size()==4;for(auto&x:vx[v])if(2*(ld)br(x.n)<w)bd=false;if(!good[v]&&!bd)gb=false;}
  if(gb&&s.ex){c34++;ld M1=0,M2=0,mk=0;for(int v=0;v<V;v++){Vs z=vs(vx[v]);M1=max(M1,z.V1);M2=max(M2,z.V2);if(v!=root&&good[v])mk=max(mk,(ld)w1(kv(vx[v])));}
   ld a=br(s.i1),b=br(s.i2);bool A1=s.V1<=2*R*R*M1,A2=mk>=a;if(!A1&&!A2){bad++;printf("Lemma 3.4(a) violated\n");}alt34a[A1?0:1]++;
   bool B1=s.V2<=8*powl(R,4)*M2,B2=2*mk>=a,B3=s.has2&&a<=2*b*M1&&2*mk>=b;if(!B1&&!B2&&!B3){bad++;printf("Lemma 3.4(b) violated\n");}alt34b[B1?0:B2?1:2]++;}
 }
 printf("seed %s trees %lld | 3.3: %lld max W/(R^2 max W_v)=%.3Lf | 3.4: %lld, (a) alternatives %lld/%lld, (b) %lld/%lld/%lld | 3.8: %lld, min v1 R^2/2^i=%.3Lf, v_2<2^i/(2R^2): %lld, y=i1,i2,diff: %lld %lld %lld, only diff: %lld | violations %lld\n",argv[1],cnt,c33,m33,c34,alt34a[0],alt34a[1],alt34b[0],alt34b[1],alt34b[2],c38,m38a,c38b,ytype[0],ytype[1],ytype[2],two,bad);
}
