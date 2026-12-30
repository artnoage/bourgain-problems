// Exhaustive / randomized test of Lemma L (local structure) and Lemma L' (envelopes).
// Lemma L is tested with general scale-D grids (gaps in [g,2g], 8g<=D) and general
// granular sets (gaps >= 2D), including sets cut by the boundary of a big box.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std;
typedef vector<int> VI;
static mt19937_64 rng(12345);
static int rnd(int a,int b){ return a+(int)(rng()%(unsigned long)(b-a+1)); }

struct Grid2 { VI a,b; vector<vector<char>> full; }; // cells [a_i,a_{i+1})x[b_j,b_{j+1})

static int cellIndex(const VI&a,int x){ // index i with a_i<=x<a_{i+1}, or -1
  if(a.empty()||x<a.front()||x>=a.back()) return -1;
  int lo=0,hi=(int)a.size()-1; while(hi-lo>1){int m=(lo+hi)/2; if(a[m]<=x) lo=m; else hi=m;} return lo; }
static bool inLam(const Grid2&G,int x,int y){ int i=cellIndex(G.a,x), j=cellIndex(G.b,y);
  if(i<0||j<0) return false; return G.full[i][j]; }

// random composition of D into parts in [g,2g]
static VI randGridD(int D,int g){ VI t={0}; int rem=D; while(rem>0){ int lo=g,hi=min(2*g,rem); 
    if(rem<=2*g){ // last part must be rem, need rem>=g
      if(rem>=g){ t.push_back(t.back()+rem); rem=0; break;} else return VI(); }
    int p=rnd(lo,hi); if(rem-p>0 && rem-p<g){ // adjust
      p = rem-g; if(p<g||p>2*g){ return VI(); } }
    t.push_back(t.back()+p); rem-=p; } return t; }

long long nL=0, failL=0;
static void testL(const Grid2&G,const VI&t,int D,int m1,int m2){
  // construct w as in the proof
  int h=D/2; int w[2]; int m[2]={m1,m2}; const VI* A[2]={&G.a,&G.b};
  for(int c=0;c<2;c++){ int lo=m[c]-h; int ai=-1; int cnt=0; for(int v:*A[c]) if(v>=lo&&v<lo+D){cnt++;ai=v;}
    if(cnt>1){ failL++; return; }
    if(cnt==0) w[c]=lo; else { int d=ai-lo; int tj=0; for(int v:t) if(v<=d) tj=v; w[c]=ai-tj; } }
  nL++;
  bool ok=true;
  // m in box
  for(int c=0;c<2;c++) if(!(m[c]>=w[c]&&m[c]<w[c]+D)) ok=false;
  // Q = Lam ∩ box is w + union of D-cells
  int k=(int)t.size()-1;
  for(int i=0;i<k&&ok;i++) for(int j=0;j<k&&ok;j++){ int c0=0,c1=0;
    for(int x=t[i];x<t[i+1];x++) for(int y=t[j];y<t[j+1];y++){ if(inLam(G,w[0]+x,w[1]+y)) c1++; else c0++; }
    if(c0&&c1) ok=false; }
  // boundary pairs
  int bp=0; double mind=1e9;
  for(int x=0;x<D;x++) for(int y=0;y<D;y++){ int qx=w[0]+x,qy=w[1]+y; if(!inLam(G,qx,qy)) continue;
    int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1};
    for(int e=0;e<4;e++){ int px=qx+dx[e],py=qy+dy[e]; if(px>=w[0]&&px<w[0]+D&&py>=w[1]&&py<w[1]+D) continue;
      if(!inLam(G,px,py)) continue; bp++; int d=max(abs(m1-qx),abs(m2-qy)); mind=min(mind,(double)d); 
      int d2=max(abs(m1-px),abs(m2-py)); if(d2<D/4.0) ok=false; } }
  if(bp>4*D) ok=false; if(mind<D/4.0) ok=false;
  if(!ok){ failL++; if(failL<5) printf("FAIL L: D=%d m=(%d,%d) w=(%d,%d) bp=%d mind=%g\n",D,m1,m2,w[0],w[1],bp,mind); }
}

// Lemma L' test
long long nLp=0, failLp=0; double maxRatio=0;
static void testLp(int N,int g,const VI&t,const vector<vector<char>>&cells,const vector<pair<int,int>>&V){
  int k=(int)t.size()-1; auto ci=[&](int x){ return cellIndex(t,x); };
  // K = number of cells meeting V
  vector<vector<char>> meet(k,vector<char>(k,0)); for(auto&p:V) meet[ci(p.first)][ci(p.second)]=1;
  int K=0; for(auto&r:meet) for(char c:r) K+=c;
  // distance of a cell to V (max norm)
  auto distCell=[&](int i,int j){ int best=1<<30; for(auto&p:V){ int dx=max(max(t[i]-p.first,p.first-(t[i+1]-1)),0); int dy=max(max(t[j]-p.second,p.second-(t[j+1]-1)),0); best=min(best,max(dx,dy)); } return best; };
  auto distPt=[&](int x,int y){ int best=1<<30; for(auto&p:V) best=min(best,max(abs(x-p.first),abs(y-p.second))); return best; };
  vector<vector<int>> comp(k,vector<int>(k,-1)); vector<vector<char>> W(k,vector<char>(k,0)); int nW=0;
  for(int i=0;i<k;i++) for(int j=0;j<k;j++) if(cells[i][j]&&distCell(i,j)<=g){ W[i][j]=1; nW++; }
  int nc=0; for(int i=0;i<k;i++) for(int j=0;j<k;j++) if(W[i][j]&&comp[i][j]<0){ vector<pair<int,int>> st={{i,j}}; comp[i][j]=nc; while(!st.empty()){ auto [a,b]=st.back(); st.pop_back(); int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1}; for(int e=0;e<4;e++){ int c=a+dx[e],d=b+dy[e]; if(c<0||d<0||c>=k||d>=k) continue; if(W[c][d]&&comp[c][d]<0){ comp[c][d]=nc; st.push_back({c,d}); } } } nc++; }
  bool ok=true; nLp++;
  if(nW>9*K) ok=false;
  // V covered, all cells within distance <= g covered (by definition of W), V subset Lambda' assumed
  for(auto&p:V) if(!W[ci(p.first)][ci(p.second)]) ok=false;
  // boundary pairs of each U_i in Lambda': q' at distance > g from V
  double sum=0;
  for(int c=0;c<nc;c++){ int mnx=1<<30,mxx=-1,mny=1<<30,mxy=-1;
    for(int i=0;i<k;i++) for(int j=0;j<k;j++) if(comp[i][j]==c){ mnx=min(mnx,t[i]); mxx=max(mxx,t[i+1]-1); mny=min(mny,t[j]); mxy=max(mxy,t[j+1]-1);
      for(int x=t[i];x<t[i+1];x++) for(int y=t[j];y<t[j+1];y++){ int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1}; for(int e=0;e<4;e++){ int px=x+dx[e],py=y+dy[e]; if(px<0||py<0||px>=N||py>=N) continue; int a=ci(px),b=ci(py); if(!cells[a][b]) continue; if(comp[a][b]==c) continue; if(comp[a][b]>=0) ok=false; if(distPt(px,py)<=g) ok=false; } } }
    int diam=max(mxx-mnx,mxy-mny); sum+=diam+2; }
  double bound=36.0*K*g; if(sum>bound) ok=false; if(K>0) maxRatio=max(maxRatio,sum/(double)(K*g));
  if(!ok){ failLp++; if(failLp<5) printf("FAIL L': N=%d g=%d K=%d nW=%d sum=%g bound=%g\n",N,g,K,nW,sum,bound); }
}

int main(int argc,char**argv){
  long long seed = argc>1?atoll(argv[1]):1; rng.seed(seed);
  int reps = argc>2?atoi(argv[2]):200;
  // Lemma L
  for(int D=8;D<=33;D++) for(int g=1;8*g<=D;g++) for(int r=0;r<reps;r++){
    VI t=randGridD(D,g); if(t.empty()) continue;
    // granular set: 3-4 grid lines per coordinate with gaps in [2D,2D+D]
    Grid2 G; int na=rnd(1,3), nb=rnd(1,3); G.a={rnd(-3,3)}; for(int i=0;i<na;i++) G.a.push_back(G.a.back()+2*D+(rnd(0,3)==0?rnd(0,D):rnd(0,3)));
    G.b={rnd(-3,3)}; for(int i=0;i<nb;i++) G.b.push_back(G.b.back()+2*D+(rnd(0,3)==0?rnd(0,D):rnd(0,3)));
    G.full.assign(na,vector<char>(nb)); int cnt=0; for(auto&row:G.full) for(auto&c:row){ c=rnd(0,1); cnt+=c; } if(!cnt) G.full[rnd(0,na-1)][rnd(0,nb-1)]=1;
    // choose test points m in Lambda: random + near grid lines/corners
    vector<pair<int,int>> pts; for(int q=0;q<30;q++){ int i=rnd(0,na-1),j=rnd(0,nb-1); if(!G.full[i][j]) continue;
      int x,y; int mode=rnd(0,2); if(mode==0){ x=rnd(G.a[i],G.a[i+1]-1); y=rnd(G.b[j],G.b[j+1]-1);} else { int e1=rnd(0,1),e2=rnd(0,1); x=e1?G.a[i]+rnd(0,D):G.a[i+1]-1-rnd(0,D); y=e2?G.b[j]+rnd(0,D):G.b[j+1]-1-rnd(0,D); x=max(G.a[i],min(G.a[i+1]-1,x)); y=max(G.b[j],min(G.b[j+1]-1,y)); }
      pts.push_back({x,y}); }
    for(auto&p:pts) testL(G,t,D,p.first,p.second);
  }
  printf("Lemma L: %lld positions, %lld failures\n",nL,failL);
  // Lemma L'
  for(int r=0;r<reps*50;r++){ int g=rnd(2,6); int k=rnd(1,7); VI t={0}; for(int i=0;i<k;i++) t.push_back(t.back()+rnd(g,2*g)); int N=t.back();
    vector<vector<char>> cells(k,vector<char>(k)); int cnt=0; double pr=(rnd(1,9))/10.0; for(auto&row:cells) for(auto&c:row){ c=(rnd(0,999)<1000*pr); cnt+=c; } if(!cnt) cells[rnd(0,k-1)][rnd(0,k-1)]=1;
    vector<pair<int,int>> V; int nv=rnd(1,6); for(int q=0;q<nv;q++){ int i=rnd(0,k-1),j=rnd(0,k-1); int tries=0; while(!cells[i][j]&&tries<200){ i=rnd(0,k-1); j=rnd(0,k-1); tries++; } if(!cells[i][j]) continue; V.push_back({rnd(t[i],t[i+1]-1),rnd(t[j],t[j+1]-1)}); }
    if(V.empty()) continue; testLp(N,g,t,cells,V); }
  printf("Lemma L': %lld cases, %lld failures, max sum/(K g) = %.3f (bound 36)\n",nLp,failLp,maxRatio);
  return 0;
}
