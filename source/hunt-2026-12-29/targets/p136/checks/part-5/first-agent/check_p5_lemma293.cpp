// First agent, Part 5: numerical illustration (long double) of Lemma 29.3, all sextuples with four indices of modulus <= sqrt2 and two large ones, |p_1| in [x,x+1).
// d=2, G = (1, (3-sqrt5)/2; ., sqrt3): 1, sqrt5, sqrt3 are linearly independent over Q, so (DC) holds for every tau>2 (Schmidt), and s=5 satisfies 2s>=4tau+1. Clusters as in Lemma 20.2, weights of 20.2.
// usage: check_p5_lemma293 rho Theta X   (rho is a test value; the text has rho<=1/8, for which the clusters in this range are very small)
//   max |Delta/Omega| / x^{2s-rho},  and for comparison max (|e(V_1)|+|e(V_2)|)/|Omega| / x^{2s-rho} (no cancellation used).
// Cases as in the text: B = both large ones in one quadruple; C = in different ones; (D1)/(D2) decided by signs and clusters.
#include <cstdio>
#include <cmath>
#include <vector>
#include <numeric>
#include <algorithm>
#include <map>
#include <string>
using namespace std; typedef long double ld; int R; vector<int> par; vector<ld> w; ld g11=1.0L,g12=0.3819660112501051518L,g22=1.7320508075688772935L; // golden, sqrt3
inline int id(int a,int b){return (a+R)*(2*R+1)+(b+R);} int fnd(int x){while(par[x]!=x){par[x]=par[par[x]];x=par[x];}return x;}
inline ld om(int a,int b){return g11*a*a+2*g12*a*b+g22*b*b;} struct V{int a,b;};
int main(int argc,char**argv){ const ld rho=(argc>1?atof(argv[1]):0.125); const int s=5; const ld Th=(argc>2?atof(argv[2]):40); int X=(argc>3?atoi(argv[3]):400); R=X+12; int M=(2*R+1)*(2*R+1); par.resize(M); iota(par.begin(),par.end(),0);
 for(int a=-R;a<=R;a++)for(int b=-R;b<=R;b++)for(int da=0;da<=3;da++)for(int db=-3;db<=3;db++){ if(da==0&&db<=0) continue; int a2=a+da,b2=b+db; if(abs(a2)>R||abs(b2)>R) continue; ld lhs=hypotl(da,db)+fabsl(om(a,b)-om(a2,b2)); if(lhs<=powl(hypotl(a,b)+hypotl(a2,b2),rho)) par[fnd(id(a,b))]=fnd(id(a2,b2)); }
 vector<ld> mx(M,0); vector<int> sz(M,0); for(int a=-R;a<=R;a++)for(int b=-R;b<=R;b++){int c=fnd(id(a,b)); mx[c]=max(mx[c],om(a,b)); sz[c]++;} w.resize(M); int big=0; for(int i=0;i<M;i++){int c=fnd(i); w[i]=powl(max(mx[c],Th),s)-powl(Th,s); big=max(big,sz[c]);} printf("rho=%.3Lf, Theta=%.2Lf, s=%d; largest cluster: %d points\n",rho,Th,s,big);
 vector<V> sm; for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++) sm.push_back({a,b}); int ns=sm.size(); int sg[6]={1,1,1,-1,-1,-1};
 for(int x: {25,50,100,200,390}){ if(x>X-10) continue; map<string,pair<ld,ld>> res; vector<V> sh; for(int a=-x-1;a<=x+1;a++)for(int b=-x-1;b<=x+1;b++){ld h=hypotl(a,b); if(h>=x&&h<x+1) sh.push_back({a,b});}
  if((int)sh.size()>700){ vector<V> t; for(size_t i=0;i<sh.size();i+=sh.size()/700) t.push_back(sh[i]); sh=t; }
  ld nrm=powl(x,2*s-rho); for(auto P:sh) for(int i=0;i<6;i++)for(int j=0;j<6;j++) if(i!=j) for(int c=0;c<ns*ns*ns*ns;c++){ V v[6]; int e=c; int sa=0,sb=0; for(int k=0;k<6;k++) if(k!=i&&k!=j){ v[k]=sm[e%ns]; e/=ns; sa+=sg[k]*v[k].a; sb+=sg[k]*v[k].b; }
     v[i]=P; sa+=sg[i]*P.a; sb+=sg[i]*P.b; v[j]={-sg[j]*sa,-sg[j]*sb}; if(v[j].a*v[j].a+v[j].b*v[j].b>P.a*P.a+P.b*P.b) continue; V l={v[0].a+v[1].a-v[3].a,v[0].b+v[1].b-v[3].b};
     auto W=[&](V u){return w[id(u.a,u.b)];}; auto O=[&](V u){return om(u.a,u.b);}; ld g1=W(v[0])+W(v[1])-W(v[3])-W(l), g2=W(l)+W(v[2])-W(v[4])-W(v[5]); ld O1=O(v[0])+O(v[1])-O(v[3])-O(l), O2=O(l)+O(v[2])-O(v[4])-O(v[5]);
     auto eq=[&](V p,V q){return p.a==q.a&&p.b==q.b;}; bool t1=eq(v[3],v[0])||eq(v[3],v[1]), t2=eq(v[2],v[4])||eq(v[2],v[5]); ld Om=O1+O2; if(fabsl(Om)<1e-9L) continue; ld e1=t1?0:g1/O1, e2=t2?0:g2/O2; ld D=e2-e1; if(D==0) continue;
     auto cl=[&](V u){return fnd(id(u.a,u.b));}; bool in1=(i==0||i==1||i==3), jn1=(j==0||j==1||j==3); string nm; if(in1==jn1){ bool d2=(sg[i]!=sg[j]&&cl(v[i])==cl(v[j])); nm=d2?"B1":"B2"; if(in1?t2:t1) nm+=" (small quadruple trivial)"; if(in1?t1:t2) nm+=" (large quadruple trivial)"; }
     else { bool d2=(sg[i]!=sg[j]&&cl(v[i])==cl(v[j])); V p1=in1?v[i]:v[j], p2=in1?v[j]:v[i]; int s1=in1?sg[i]:sg[j], s2=in1?sg[j]:sg[i]; bool a1=(s1==1&&cl(l)==cl(p1)), a2=(s2==-1&&cl(l)==cl(p2)); if(!d2) nm="C1"; else { if(a1!=a2) nm="C2 with different alternatives (should not occur)"; else nm=a1?"C2b":"C2a"; } if(t1||t2) nm+=" (one trivial)"; }
     auto&q=res[nm]; q.first=max(q.first,fabsl(D/Om)/nrm); q.second=max(q.second,(fabsl(e1)+fabsl(e2))/fabsl(Om)/nrm); }
  printf("x=%d\n",x); for(auto&r:res) printf("   %-52s max %.4Le    without the cancellation %.4Le\n",r.first.c_str(),r.second.first,r.second.second); fflush(stdout); } }
