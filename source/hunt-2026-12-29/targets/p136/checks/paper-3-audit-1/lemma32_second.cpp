// Lemma 3.2, d=2: enumerate ALL non-trivial resonances (after cancellation) with sigma_1 != sigma_2 whose
// indices other than the pair (q_1,q_2) lie in the ball |q|<=b0; q_1 is then the solution of a linear system.
// generic metric : S=0.    algebraic metric (1.3): Q1=x^2+3y^2, Q2=2xy both conserved.
// Output, with x=|q1|, b=|q3|, y=|q4| (test of the second derivation in AUDIT.md, Section 6, B, and of (3.3)):
//   metric 0: maximum of (x-b)/y^2 and of x/y^2;   metric 1: maximum of x/(b y^2+b) and of x/(b y^2).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef long long ll;
struct P{ll x,y; bool operator==(const P&o)const{return x==o.x&&y==o.y;} bool operator<(const P&o)const{return x<o.x||(x==o.x&&y<o.y);}};
static inline ll nn(const P&a){return a.x*a.x+a.y*a.y;}
struct Res{ map<ll,array<double,4>> best; ll count=0; double min1=1e18,min2=1e18; double maxx=0; vector<P> w1,w2; bool q4zero=false; };
int main(int argc,char**argv){
  int deg=atoi(argv[1]); int b0sq=atoi(argv[2]); int metric=atoi(argv[3]);
  int h=deg/2-1; // number of remaining indices of each sign
  double mu1= metric==0?2:3, mu2= metric==0?1:1.5;
  vector<P> pts; int R=(int)floor(sqrt((double)b0sq)+1e-9);
  for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++) if(x*x+y*y<=b0sq) pts.push_back({x,y});
  int N=pts.size();
  // multisets of size h with (sum, quadratic data)
  struct T{ll s1,s2; ll a,b,c; array<int,3> id;};
  vector<T> tr;
  function<void(int,int,array<int,3>)> rec=[&](int k,int start,array<int,3> id){
    if(k==h){T t; t.s1=t.s2=t.a=t.b=t.c=0; for(int i=0;i<h;i++){P p=pts[id[i]]; t.s1+=p.x;t.s2+=p.y; t.a+=p.x*p.x; t.b+=p.x*p.y; t.c+=p.y*p.y;} t.id=id; tr.push_back(t); return;}
    for(int i=start;i<N;i++){id[k]=i; rec(k+1,i,id);} };
  rec(0,0,{0,0,0});
  fprintf(stderr,"points %d multisets %zu\n",N,tr.size());
  int nth=omp_get_max_threads(); vector<Res> res(nth);
  #pragma omp parallel for schedule(dynamic,16)
  for(size_t i=0;i<tr.size();i++){
    Res&r=res[omp_get_thread_num()]; const T&n=tr[i];
    for(size_t j=0;j<tr.size();j++){
      const T&m=tr[j];
      // q1 - q2 = alpha = sum m - sum n ; q1 has sign +, q2 sign -
      ll ax=m.s1-n.s1, ay=m.s2-n.s2; if(ax==0&&ay==0) continue;
      P q1;
      if(metric==0){
        // q1(x)a + a(x)q1 = a(x)a + sum m(x)m - sum n(x)n
        ll t11=ax*ax+m.a-n.a, t12=ax*ay+m.b-n.b, t22=ay*ay+m.c-n.c;
        ll A=ax*ax+ay*ay; ll vx=t11*ax+t12*ay, vy=t12*ax+t22*ay; ll q=vx*ax+vy*ay; // q = 2<q1,a>A
        // q1 = (v - a*q/(2A))/A
        ll nx=2*A*vx-ax*q, ny=2*A*vy-ay*q, den=2*A*A;
        if(nx%den||ny%den) continue; q1={nx/den,ny/den};
        if(2*q1.x*ax!=t11||2*q1.y*ay!=t22||q1.x*ay+q1.y*ax!=t12) continue;
      } else {
        // 2(a1 q1x + 3 a2 q1y) = a1^2+3a2^2 + sum m - sum n ;   2(a2 q1x + a1 q1y) = 2a1a2 + 2(sum m xy - sum n xy)
        ll r1=ax*ax+3*ay*ay+(m.a+3*m.c)-(n.a+3*n.c), r2=ax*ay+m.b-n.b; // r1 = 2(...), r2 = (a2 q1x + a1 q1y)
        ll det=ax*ax-3*ay*ay; // nonzero
        // [a1 3a2; a2 a1] q = (r1/2, r2)
        ll nx=r1*ax-6*ay*r2, ny=2*ax*r2-ay*r1, den=2*det;
        if(nx%den||ny%den) continue; q1={nx/den,ny/den};
      }
      P q2={q1.x-ax,q1.y-ay};
      // no common index between plus and minus sets
      bool ok=!(q1==q2);
      for(int a=0;a<h&&ok;a++){ if(pts[m.id[a]]==q1) ok=false; if(pts[n.id[a]]==q2) ok=false; for(int b=0;b<h&&ok;b++) if(pts[n.id[a]]==pts[m.id[b]]) ok=false; }
      if(!ok) continue;
      ll v[8]; int k=0; v[k++]=nn(q1); v[k++]=nn(q2); for(int a=0;a<h;a++){v[k++]=nn(pts[n.id[a]]); v[k++]=nn(pts[m.id[a]]);}
      sort(v,v+k,greater<ll>());
      if(v[3]==0){r.q4zero=true; continue;}
      double x=sqrt((double)v[0]), q3=sqrt((double)v[2]), q4=sqrt((double)v[3]);
      double f1= metric==0 ? -(x-q3)/(double)v[3] : -(x)/(q3*(double)v[3]+q3), f2= metric==0 ? -(x)/(double)v[3] : -(x)/(q3*(double)v[3]);
      r.count++; r.maxx=max(r.maxx,x);
      auto it=r.best.find(v[2]); if(it==r.best.end()) r.best[v[2]]={f1,f2,x,1}; else {auto&b=it->second; b[0]=min(b[0],f1); b[1]=min(b[1],f2); b[2]=max(b[2],x); b[3]+=1;}
      auto store=[&](vector<P>&w){w.clear(); w.push_back(q1); w.push_back(q2); for(int a=0;a<h;a++) w.push_back(pts[n.id[a]]); for(int a=0;a<h;a++) w.push_back(pts[m.id[a]]);};
      if(f1<r.min1){r.min1=f1; store(r.w1);} if(f2<r.min2){r.min2=f2; store(r.w2);}
    }
  }
  Res t; for(auto&r:res){ t.count+=r.count; t.maxx=max(t.maxx,r.maxx); t.q4zero|=r.q4zero; if(r.min1<t.min1){t.min1=r.min1;t.w1=r.w1;} if(r.min2<t.min2){t.min2=r.min2;t.w2=r.w2;}
    for(auto&kv:r.best){auto it=t.best.find(kv.first); if(it==t.best.end()) t.best[kv.first]=kv.second; else {auto&b=it->second; b[0]=min(b[0],kv.second[0]); b[1]=min(b[1],kv.second[1]); b[2]=max(b[2],kv.second[2]); b[3]+=kv.second[3];}} }
  printf("degree %d metric %s b0^2=%d: resonances found %lld, max |q1| = %.1f, any with q4=0: %d\n",deg,metric?"(1.3) sqrt2":"generic S=0",b0sq,t.count,t.maxx,(int)t.q4zero);
  printf("  max %s = %.4f at q1=(%lld,%lld) q2=(%lld,%lld) rest",metric?"x/(b y^2+b)":"(x-b)/y^2",-t.min1,t.w1[0].x,t.w1[0].y,t.w1[1].x,t.w1[1].y); for(size_t i=2;i<t.w1.size();i++) printf(" (%lld,%lld)",t.w1[i].x,t.w1[i].y);
  printf("\n  max %s = %.4f at q1=(%lld,%lld) q2=(%lld,%lld) rest",metric?"x/(b y^2)":"x/y^2",-t.min2,t.w2[0].x,t.w2[0].y,t.w2[1].x,t.w2[1].y); for(size_t i=2;i<t.w2.size();i++) printf(" (%lld,%lld)",t.w2[i].x,t.w2[i].y);
  printf("\n  |q3|^2 : the two maxima, max |q1|, max|q1|/|q3|^mu1\n");
  for(auto&kv:t.best) printf("  %3lld : %.4f %.4f %9.1f %.3f\n",kv.first,-kv.second[0],-kv.second[1],kv.second[2],kv.second[2]/pow(sqrt((double)kv.first),mu1));
}
