// Test program of the author of the paper p136-cubic-nls-flat-tori-all-small-data. Subject: Lemma 3.2; arguments: radius, half of the degree, D or A. Evidence, not a part of a proof.
// Lemma "high harmonics", opposite signs of q1,q2: choose q3..q_{2j} in a ball, solve the linear equations for q1.
// d = 2. mode D: S = 0 (three equations). mode A: G = (1 sqrt2; sqrt2 3), i.e. G = G1 + sqrt2 G2, G1 = diag(1,3), G2 = offdiag 1 (two equations).
// Prints the minimum of |q3||q4|/x, the maximum of x/(b y^2+b), the minimum of |q3|^3/x (mode A), |q3|^2/x (mode D).
#include <cstdio>
#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdlib>
using namespace std; typedef long long ll;
int main(int argc,char**argv){ int R=atoi(argv[1]); int j=atoi(argv[2]); char mode=argv[3][0];
 vector<array<int,2>> P; for(int a=-R;a<=R;a++)for(int b=-R;b<=R;b++) if(a*a+b*b<=R*R) P.push_back({a,b});
 int n=P.size(); int np=j-1, nm=j-1; // remaining plus and minus indices
 ll cnt=0; double mn=1e9,mx=0,m3=1e9,xm=0; int w=np+nm;
 vector<int> id(w,0);
 // enumerate multisets of plus and of minus indices
 vector<vector<int>> S; { vector<int> c(np,0); while(true){ S.push_back(c); int k=np-1; while(k>=0&&c[k]==n-1)k--; if(k<0)break; int v=c[k]+1; for(int t=k;t<np;t++)c[t]=v; } }
 for(auto&cp:S)for(auto&cm:S){ bool bad=false; for(int a:cp)for(int b:cm) if(a==b)bad=true; if(bad)continue;
  ll s1=0,s2=0,q11=0,q12=0,q22=0; for(int a:cp){auto&p=P[a];s1+=p[0];s2+=p[1];q11+=p[0]*p[0];q12+=p[0]*p[1];q22+=p[1]*p[1];}
  for(int a:cm){auto&p=P[a];s1-=p[0];s2-=p[1];q11-=p[0]*p[0];q12-=p[0]*p[1];q22-=p[1]*p[1];}
  // q1 - q2 = al = -(s1,s2);  q1(x)q1 - q2(x)q2 + Q = 0,  q2 = q1-al: q1(x)al + al(x)q1 - al(x)al + Q = 0
  ll a1=-s1,a2=-s2; if(!a1&&!a2)continue; ll x1,x2;
  if(mode=='D'){ // 2 x1 a1 = a1^2 - q11 ; 2 x2 a2 = a2^2-q22 ; x1 a2 + x2 a1 = a1 a2 - q12
   ll r1=a1*a1-q11,r2=a2*a2-q22,r3=a1*a2-q12;
   if(a1){ if(r1%(2*a1))continue; x1=r1/(2*a1); ll t=r3-x1*a2; if(t%a1)continue; x2=t/a1; if(2*x2*a2!=r2)continue; }
   else { if(r1)continue; if(r2%(2*a2))continue; x2=r2/(2*a2); if(r3%a2)continue; x1=r3/a2; }
  } else { // tr G1: 2(x1 a1+3 x2 a2) = a1^2+3a2^2-(q11+3q22);  tr G2 (off-diagonal, factor 2): 2(x1 a2+x2 a1) = 2 a1 a2 - 2 q12
   ll r1=a1*a1+3*a2*a2-q11-3*q22, r2=a1*a2-q12; if(r1%2)continue; r1/=2; ll det=a1*a1-3*a2*a2; ll n1=r1*a1-3*a2*r2, n2=a1*r2-a2*r1; if(n1%det||n2%det)continue; x1=n1/det; x2=n2/det; }
  ll y1=x1-a1,y2=x2-a2; bool c=false; for(int a:cm) if(P[a][0]==x1&&P[a][1]==x2)c=true; for(int a:cp) if(P[a][0]==y1&&P[a][1]==y2)c=true; if(c)continue; if(x1==y1&&x2==y2)continue;
  vector<double> r; for(int a:cp)r.push_back(hypot(P[a][0],P[a][1])); for(int a:cm)r.push_back(hypot(P[a][0],P[a][1])); double u=hypot(x1,x2),v=hypot(y1,y2); r.push_back(u); r.push_back(v); sort(r.rbegin(),r.rend());
  double x=r[0],b=r[2],y=r[3]; cnt++; if(y<1){printf("y<1 !\n");return 1;} mn=min(mn,b*y/x); mx=max(mx,x/(b*y*y+b)); m3=min(m3,(mode=='D'?b*b:b*b*b)/x); xm=max(xm,x); }
 printf("mode %c radius %d degree %d: number %lld, largest x %.1f, min |q3||q4|/x %.4f, max x/(b y^2+b) %.4f, min b^%d/x %.4f\n",mode,R,2*j,cnt,xm,mn,mx,mode=='D'?2:3,m3); }
