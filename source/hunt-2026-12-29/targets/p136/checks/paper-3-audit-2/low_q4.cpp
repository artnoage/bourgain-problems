// Can q_4 be low while q_3 is large, for a torus with (A1),(A2) but without (DC)?  Torus (1.3): forms Q1=x^2+3y^2, Q2=2xy, d=2.
// Sextic resonances with sigma_1=1, sigma_2=-1, q_3 large, three further indices of modulus <= Y.
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std; typedef long long ll; struct V{ll a,b;};
static ll n2(V v){return v.a*v.a+v.b*v.b;}
static bool eq(V u,V v){return u.a==v.a&&u.b==v.b;}
int main(int c,char**v){ int R=atoi(v[1]), Y2=atoi(v[2]); vector<V> sm; int Y=(int)sqrt((double)Y2);
 for(int a=-Y;a<=Y;a++)for(int b=-Y;b<=Y;b++) if(a*a+b*b<=Y2) sm.push_back({a,b});
 vector<double> best(R+2,0); vector<double> xb(R+2,0); long cnt=0; double top=0;
 for(int qa=-R;qa<=R;qa++)for(int qb=-R;qb<=R;qb++){ V q3{qa,qb}; if(n2(q3)>R*R||n2(q3)<=Y2) continue;
  for(int s3=-1;s3<=1;s3+=2) for(V p1:sm)for(V p2:sm)for(V p3:sm){ int g1=-s3,g2=1,g3=-1;
   V al{-(s3*q3.a+g1*p1.a+g2*p2.a+g3*p3.a),-(s3*q3.b+g1*p1.b+g2*p2.b+g3*p3.b)}; if(!al.a&&!al.b) continue;
   auto Q1=[](V u){return u.a*u.a+3*u.b*u.b;}; auto Q2=[](V u){return 2*u.a*u.b;};
   ll r1=-(s3*Q1(q3)+g1*Q1(p1)+g2*Q1(p2)+g3*Q1(p3))+Q1(al), r2=-(s3*Q2(q3)+g1*Q2(p1)+g2*Q2(p2)+g3*Q2(p3))+Q2(al);
   // 2(al.a x+3 al.b y)=r1 ; 2(al.b x+al.a y)=r2
   ll det=2*(al.a*al.a-3*al.b*al.b); ll X=r1*al.a-3*al.b*r2, Z=al.a*r2-al.b*r1;
   if(det==0) continue; if(X%det||Z%det) continue; V q1{X/det,Z/det}, q2{q1.a-al.a,q1.b-al.b};
   V pos[3],neg[3]; int np=0,nn=0; pos[np++]=q1; neg[nn++]=q2; (s3==1?pos[np++]:neg[nn++])=q3; (g1==1?pos[np++]:neg[nn++])=p1; pos[np++]=p2; neg[nn++]=p3;
   bool bad=false; for(int i=0;i<3;i++)for(int j=0;j<3;j++) if(eq(pos[i],neg[j])) bad=true; if(bad) continue;
   ll m[6]={n2(q1),n2(q2),n2(q3),n2(p1),n2(p2),n2(p3)}; sort(m,m+6); double b=sqrt((double)m[3]), y=sqrt((double)m[2]), x=sqrt((double)m[5]); cnt++;
   double q=b/y; if(q>top+1e-9){top=q; printf("|q3|=%.2f |q4|=%.2f |q1|=%.2f : n=(%lld,%lld),(%lld,%lld),(%lld,%lld) m=(%lld,%lld),(%lld,%lld),(%lld,%lld)\n",b,y,x,pos[0].a,pos[0].b,pos[1].a,pos[1].b,pos[2].a,pos[2].b,neg[0].a,neg[0].b,neg[1].a,neg[1].b,neg[2].a,neg[2].b);}
  }}
 printf("R=%d Y^2=%d: %ld resonances, largest |q3|/|q4| = %.3f\n",R,Y2,cnt,top); }
