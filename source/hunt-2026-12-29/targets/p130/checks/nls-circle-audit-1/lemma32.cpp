// Exact enumeration tests for Lemma 3.2 (e=1) and for (a'), (b') of Section 3.7 (e=2,3,4).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <functional>
#include <array>
typedef long long ll;
typedef __int128 LL;
static LL pw(LL x,int k){LL r=1;while(k--)r*=x;return r;}
static ll ab(ll x){return x<0?-x:x;}
static ll br(ll x){return std::max<ll>(1,ab(x));}

int main(){
  // (a): r=4, all quadruples with |n|<=B
  for(int e=1;e<=4;e++){
    ll B= e==1?260:120;
    double minratio=1e300; ll cnt=0,bad=0,viol=0; ll minD=1LL<<60;
    double cmin=1e300;
    for(ll a=-B;a<=B;a++)for(ll b=a;b<=B;b++)for(ll c=-B;c<=B;c++){
      ll d=a+b-c; if(d<c||ab(d)>B)continue;
      if((c==a&&d==b))continue; // k=0
      // conjugate pair?
      if(c==a||c==b||d==a||d==b){printf("conjugate pair with k!=0 ?? %lld %lld %lld %lld\n",a,b,c,d);return 1;}
      LL D=pw(a,2*e)+pw(b,2*e)-pw(c,2*e)-pw(d,2*e); if(D<0)D=-D;
      ll w1=std::max({br(a),br(b),br(c),br(d)}); ll wm=std::min({br(a),br(b),br(c),br(d)});
      cnt++;
      if(D<2||D%2!=0){viol++;}
      if(e==1){
        bool good= 8*D>=w1; bool allbig=2*wm>=w1;
        if(!good&&!allbig)viol++;
        if(!good)bad++;
        if(2*wm<w1) minratio=std::min(minratio,(double)D/w1); // non-"all large" ones
      } else {
        // |D| >= c_e w1, c_e=min(1/8,2^{3-2e})
        double ce=std::min(0.125,std::pow(2.0,3-2*e));
        if((double)D<ce*w1)viol++;
        cmin=std::min(cmin,(double)D/w1);
      }
      if(D<minD)minD=(ll)D;
    }
    printf("(a) e=%d box %lld: %lld quadruples, violations %lld, bad (not good) %lld, min|D|=%lld, min D/w1 over not-all-large %.4f, min D/w1 (e>1) %.4f\n",e,B,cnt,viol,bad,minD,minratio,cmin);
  }
  // (b): reduced monomials: n1=w1>0 with sign +, n2,n3 arbitrary, r-3 small letters |n_i|<=h, h = w1^{1/2}/(8r). r = total number of letters.
  for(int e=1;e<=3;e++) for(int r=4;r<=8;r+=2){
    ll w0=(ll)(8*r)*(8*r);
    std::vector<ll> ws;
    if(r==4){for(ll w=w0;w<w0*12;w+= (w<w0*2?1:97))ws.push_back(w);}
    else if(r==6){for(ll w=w0;w<w0*10;w+=(w<w0*1.05?1:211))ws.push_back(w);}
    else {for(ll w=w0;w<w0*5;w+=(w<w0*1.01?1:503))ws.push_back(w);}
    double minr=1e300; ll cnt=0,viol=0;
    for(ll w:ws){
      ll h=(ll)std::floor(std::sqrt((double)w)/(8*r)+1e-12);
      while((8*r)*(8*r)*h*h>w)h--;
      if(h<1)continue;
      int ns=r-3;
      // enumerate the aggregated (s, q=sum sign n^{2e}, charge) of the small letters through a set
      std::vector<std::array<ll,3>> st; st.push_back({0,0,0});
      std::vector<std::vector<std::array<ll,3>>> lev;
      for(int i=0;i<ns;i++){
        std::vector<std::array<ll,3>> nx;
        for(auto&t:st)for(ll n=-h;n<=h;n++)for(int sg=-1;sg<=1;sg+=2){
          nx.push_back({t[0]+sg*n,t[1]+sg*(ll)pw(n,2*e),t[2]+sg});
        }
        std::sort(nx.begin(),nx.end()); nx.erase(std::unique(nx.begin(),nx.end()),nx.end()); st=nx;
      }
      for(int s2=-1;s2<=1;s2+=2)for(int s3=-1;s3<=1;s3+=2){
        for(auto&t:st){
          if(1+s2+s3+t[2]!=0)continue;
          for(ll n2=-w;n2<=w;n2++){
            // w + s2 n2 + s3 n3 + t0 = 0
            ll n3=-(w+s2*n2+t[0])*s3;
            if(ab(n3)>ab(n2))continue;
            // no conjugate pair among n1,n2,n3
            if(s2==-1&&n2==w)continue; if(s3==-1&&n3==w)continue; if(s2*s3==-1&&n2==n3)continue;
            LL D=pw(w,2*e)+s2*pw(n2,2*e)+s3*pw(n3,2*e)+t[1]; if(D<0)D=-D;
            cnt++;
            if(2*D<w){viol++; if(viol<5)printf("VIOL e=%d r=%d w=%lld n2=%lld n3=%lld s2=%d s3=%d t=(%lld,%lld)\n",e,r,w,n2,n3,s2,s3,t[0],t[1]);}
            minr=std::min(minr,(double)D/w);
          }
        }
      }
    }
    printf("(b) e=%d r=%d: %lld configurations, violations of |D|>=w1/2: %lld, min |D|/w1 = %.4f\n",e,r,cnt,viol,minr);
    fflush(stdout);
  }
  return 0;
}
