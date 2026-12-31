// Lemma 3.2, degree six, d=2: enumerate q3..q6 in a box, solve for q1 (q2=q1-alpha).
// sigma pattern: s1=+1,s2=-1 (opposite signs), and s3..s6 two + and two - (total three + and three -).
// mode 0: (DC): S=0.  mode 1: torus G=[[1,sqrt2],[sqrt2,3]]: tr(G1 S)=tr(G2 S)=0, G1=diag(1,3), G2=offdiag.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
typedef long long ll;
struct V{ll x,y;};
static inline ll n2(V a){return a.x*a.x+a.y*a.y;}
int main(int argc,char**argv){
  int b=atoi(argv[1]); int mode=atoi(argv[2]);
  vector<V> P; for(int x=-b;x<=b;x++)for(int y=-b;y<=b;y++) if(x*x+y*y<=b*b) P.push_back({x,y});
  int s[4]={1,1,-1,-1};
  double m1=0,m2=0,m3=0,m4=1e9,mby=0; long long cnt=0, cntbad=0; V w1[6];
  for(auto a:P)for(auto c:P){ // plus: a,c  (unordered)
    if(c.x<a.x||(c.x==a.x&&c.y<a.y)) continue;
    for(auto e:P)for(auto f:P){
      if(f.x<e.x||(f.x==e.x&&f.y<e.y)) continue;
      // n = q1,a,c ; m = q2,e,f
      if((a.x==e.x&&a.y==e.y)||(a.x==f.x&&a.y==f.y)||(c.x==e.x&&c.y==e.y)||(c.x==f.x&&c.y==f.y)) continue;
      ll ax=-(a.x+c.x-e.x-f.x), ay=-(a.y+c.y-e.y-f.y);
      if(ax==0&&ay==0) continue;
      ll Mxx=ax*ax-(a.x*a.x+c.x*c.x-e.x*e.x-f.x*f.x);
      ll Myy=ay*ay-(a.y*a.y+c.y*c.y-e.y*e.y-f.y*f.y);
      ll Mxy=ax*ay-(a.x*a.y+c.x*c.y-e.x*e.y-f.x*f.y);
      ll X,Y;
      if(mode==0){
        // 2 X ax = Mxx, 2 Y ay = Myy, X ay + Y ax = Mxy
        if(ax!=0){ if(Mxx%(2*ax)) continue; X=Mxx/(2*ax); ll r=Mxy-X*ay; if(r%ax) continue; Y=r/ax; if(2*Y*ay!=Myy) continue;}
        else { if(Mxx!=0) continue; if(Myy%(2*ay)) continue; Y=Myy/(2*ay); if(Mxy%ay) continue; X=Mxy/ay; }
      } else {
        // 2(ax X + 3 ay Y) = Mxx+3Myy ; 2(ay X + ax Y)=2 Mxy
        ll R1=Mxx+3*Myy, R2=2*Mxy; // [2ax,6ay;2ay,2ax]
        ll det=4*ax*ax-12*ay*ay; ll nx=R1*2*ax-6*ay*R2, ny=2*ax*R2-2*ay*R1;
        if(det==0){printf("det zero!\n");return 1;}
        if(nx%det||ny%det) continue; X=nx/det;Y=ny/det;
      }
      V q1={X,Y},q2={X-ax,Y-ay};
      // exclude common indices
      auto eq=[](V u,V v){return u.x==v.x&&u.y==v.y;};
      if(eq(q1,e)||eq(q1,f)||eq(q2,a)||eq(q2,c)) continue;
      ll L[6]={n2(q1),n2(q2),n2(a),n2(c),n2(e),n2(f)}; sort(L,L+6); reverse(L,L+6);
      cnt++;
      double x=sqrt((double)L[0]),x2=sqrt((double)L[1]),bb=sqrt((double)L[2]),yy=sqrt((double)L[3]);
      if(L[3]==0){cntbad++;continue;} mby=max(mby,bb/yy);
      if(mode==0){ m1=max(m1,x/(bb*bb)); if(x/(bb*yy)>m2){m2=x/(bb*yy); w1[0]=q1;w1[1]=a;w1[2]=c;w1[3]=q2;w1[4]=e;w1[5]=f;} }
      else { m1=max(m1,x/(bb*bb*bb)); if(x/pow(bb*yy,1.5)>m2){m2=x/pow(bb*yy,1.5);w1[0]=q1;w1[1]=a;w1[2]=c;w1[3]=q2;w1[4]=e;w1[5]=f;} m3=max(m3,x/(bb*yy*yy+bb)); }
      m4=min(m4,x2/x);
    }
  }
  printf("mode %d b=%d resonances %lld, with q4=0: %lld, max x/b^mu1=%.4f, max x/(b y)^mu2=%.4f, max x/(b^{d-1}y^2+b)=%.4f, min |q2|/|q1|=%.4f\n",mode,b,cnt,cntbad,m1,m2,m3,m4);
  printf("  max |q3|/|q4|=%.4f\n",mby); printf("  extremal: n=(%lld,%lld),(%lld,%lld),(%lld,%lld) m=(%lld,%lld),(%lld,%lld),(%lld,%lld)\n",w1[0].x,w1[0].y,w1[1].x,w1[1].y,w1[2].x,w1[2].y,w1[3].x,w1[3].y,w1[4].x,w1[4].y,w1[5].x,w1[5].y);
}
