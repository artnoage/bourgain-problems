// Exhaustive tests for small parameters.
// (1) Lemma L, one coordinate (the construction is coordinatewise): all D<=26, all g with 8g<=D, all D-grids with gaps in [g,2g],
//     all offsets c=a_i-(m-h) in [0,D) and "no a_i". Checks: m in box, only a_i in the box, a_i = w + grid point, distances of m to both ends.
// (2) Lemma L in two coordinates, D=8,9,10 (g=1): all D-grids, one interior corner (a,b) of the coarse grid, all 15 nonempty choices of the four
//     quadrants, all m within distance D of the corner (this includes the edge of the big box: missing quadrants), full check of Q, boundary pairs.
// (3) Lemma L', g=2: all grids with k<=3 gaps in [2,4], all Lambda' in R_N, all one point sets V; k=2: also all two point sets V.
#include <cstdio>
#include <vector>
#include <functional>
#include <algorithm>
#include <cstdlib>
using namespace std; typedef vector<int> VI;
static void comps(int D,int g,const function<void(const VI&)>&f){ VI t={0}; function<void()> rec=[&](){ int r=D-t.back(); if(!r){f(t);return;} for(int p=g;p<=2*g&&p<=r;p++){ t.push_back(t.back()+p); rec(); t.pop_back(); } }; rec(); }
int main(){
  long long n1=0,f1=0;
  for(int D=8;D<=26;D++) for(int g=1;8*g<=D;g++) comps(D,g,[&](const VI&t){ int h=D/2; // m=0
    for(int c=-1;c<D;c++){ int lo=-h,w; int a=1<<20; if(c<0) w=lo; else { a=lo+c; int tj=0; for(int v:t) if(v<=c) tj=v; w=a-tj; if(tj==D) f1++; }
      n1++; bool ok = (w<=0&&0<w+D); // m in box
      if(c>=0){ ok&= (a>=w&&a<w+D); bool on=false; for(int v:t) if(w+v==a) on=true; ok&=on; ok&= (a-2*D<w)&&(a+2*D>=w+D); }
      else { /* no a_i in [lo,lo+D)=box */ }
      ok&= 4*(0-w)>=D && 4*(w+D-1-0)>=D; if(!ok) f1++; } });
  printf("(1) one coordinate, exhaustive: %lld cases, %lld failures\n",n1,f1);
  long long n2=0,f2=0;
  for(int D=8;D<=10;D++){ int g=1; vector<VI> grids; comps(D,g,[&](const VI&t){grids.push_back(t);}); int h=D/2;
    for(auto&t:grids){ int k=t.size()-1; for(int q=1;q<16;q++) for(int m1=-D;m1<D;m1++) for(int m2=-D;m2<D;m2++){
        auto in=[&](int x,int y){ if(x<-2*D||y<-2*D||x>=2*D||y>=2*D) return false; int i=(x>=0),j=(y>=0); return (bool)((q>>(2*i+j))&1); };
        if(!in(m1,m2)) continue; int m[2]={m1,m2},w[2];
        for(int c=0;c<2;c++){ int lo=m[c]-h; int a=-(1<<20); int cnt=0; for(int v:{-2*D,0,2*D}) if(v>=lo&&v<lo+D){a=v;cnt++;} if(cnt>1){f2++;} if(!cnt) w[c]=lo; else { int tj=0; for(int v:t) if(v<=a-lo) tj=v; w[c]=a-tj; } }
        bool ok=true; for(int i=0;i<k&&ok;i++) for(int j=0;j<k&&ok;j++){ int v=in(w[0]+t[i],w[1]+t[j]); for(int x=t[i];x<t[i+1];x++) for(int y=t[j];y<t[j+1];y++) if((int)in(w[0]+x,w[1]+y)!=v) ok=false; }
        int bp=0; for(int x=0;x<D;x++) for(int y=0;y<D;y++) if(x==0||y==0||x==D-1||y==D-1){ int qx=w[0]+x,qy=w[1]+y; if(!in(qx,qy)) continue; int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1}; for(int e=0;e<4;e++){ int px=qx+dx[e],py=qy+dy[e]; if(px>=w[0]&&px<w[0]+D&&py>=w[1]&&py<w[1]+D) continue; if(!in(px,py)) continue; bp++; if(4*max(abs(m1-qx),abs(m2-qy))<D) ok=false; } }
        if(bp>4*D) ok=false; n2++; if(!ok) f2++; } } }
  printf("(2) two coordinates, exhaustive (D=8,9,10): %lld cases, %lld failures\n",n2,f2);
  long long n3=0,f3=0; double mr=0; int g=2;
  for(int k=1;k<=3;k++){ vector<VI> grids; function<void(VI)> rec=[&](VI t){ if((int)t.size()==k+1){grids.push_back(t);return;} for(int p=g;p<=2*g;p++){ VI u=t; u.push_back(u.back()+p); rec(u);} }; rec({0});
    for(auto&t:grids){ int N=t.back(); VI ci(N); for(int i=0;i<k;i++) for(int x=t[i];x<t[i+1];x++) ci[x]=i;
      for(int L=1;L<(1<<(k*k));L++){ auto full=[&](int i,int j){return (L>>(i*k+j))&1;}; vector<pair<int,int>> pts; for(int x=0;x<N;x++) for(int y=0;y<N;y++) if(full(ci[x],ci[y])) pts.push_back({x,y});
        auto test=[&](const vector<pair<int,int>>&V){ int K=0; { int mask=0; for(auto&p:V) mask|=1<<(ci[p.first]*k+ci[p.second]); K=__builtin_popcount(mask);} 
          VI W(k*k,0),comp(k*k,-1); int nW=0; for(int i=0;i<k;i++) for(int j=0;j<k;j++) if(full(i,j)){ int best=1<<20; for(auto&p:V){ int dx=max(max(t[i]-p.first,p.first-t[i+1]+1),0),dy=max(max(t[j]-p.second,p.second-t[j+1]+1),0); best=min(best,max(dx,dy)); } if(best<=g){W[i*k+j]=1;nW++;} }
          bool ok=(nW<=9*K); int nc=0; for(int c=0;c<k*k;c++) if(W[c]&&comp[c]<0){ VI st={c}; comp[c]=nc; while(!st.empty()){ int u=st.back(); st.pop_back(); int i=u/k,j=u%k; int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1}; for(int e=0;e<4;e++){ int a=i+dx[e],b=j+dy[e]; if(a<0||b<0||a>=k||b>=k) continue; int z=a*k+b; if(W[z]&&comp[z]<0){comp[z]=nc;st.push_back(z);} } } nc++; }
          for(auto&p:V) if(comp[ci[p.first]*k+ci[p.second]]<0) ok=false;
          double sum=0; for(int c=0;c<nc;c++){ int a0=1<<20,a1=-1,b0=1<<20,b1=-1; for(int z=0;z<k*k;z++) if(comp[z]==c){ a0=min(a0,t[z/k]); a1=max(a1,t[z/k+1]-1); b0=min(b0,t[z%k]); b1=max(b1,t[z%k+1]-1);} sum+=max(a1-a0,b1-b0)+2; }
          for(auto&p:pts){ int c=comp[ci[p.first]*k+ci[p.second]]; if(c<0) continue; int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1}; for(int e=0;e<4;e++){ int a=p.first+dx[e],b=p.second+dy[e]; if(a<0||b<0||a>=N||b>=N) continue; if(!full(ci[a],ci[b])) continue; int c2=comp[ci[a]*k+ci[b]]; if(c2==c) continue; if(c2>=0) ok=false; int best=1<<20; for(auto&v:V) best=min(best,max(abs(a-v.first),abs(b-v.second))); if(best<=g) ok=false; } }
          if(sum>36.0*K*g) ok=false; mr=max(mr,sum/(K*g)); n3++; if(!ok) f3++; };
        for(auto&p:pts) test({p}); if(k==2) for(size_t i=0;i<pts.size();i++) for(size_t j=i+1;j<pts.size();j++) test({pts[i],pts[j]}); } } }
  printf("(3) Lemma L', exhaustive (g=2,k<=3): %lld cases, %lld failures, max sum/(Kg)=%.2f\n",n3,f3,mr);
}
