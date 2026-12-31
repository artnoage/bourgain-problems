// Numerical illustration (floating point) of Proposition 27.2.
// The cubic system  i v_n' = omega_n v_n + lambda sum_{n+l=n1+n2} conj(v_l) v_n1 v_n2  is restricted to 15 modes:
// the six modes of the resonant sextuple (26.6) and the nine inner modes l = n_i+n_j-m_k.
// Data: |v| = eps for the six modes, phase of the sextic monomial pi/2, zero for the inner modes.  Then kappa.J = 0 at t = 0,
// and a non-zero coefficient of the sextic monomial would move the actions by about eps^3 within the time eps^-3 (pendulum).
// Case 0: all nine inner modes present (the nine terms add up to 0).
// Case k = 1..9: inner mode k is removed, so that one of the nine terms is missing.
// Output: the largest change of the time averages (windows of length W) of the actions of the six modes, divided by eps^3.
#include <cstdio>
#include <cmath>
#include <complex>
#include <vector>
#include <cstdlib>
#include <algorithm>
using namespace std; typedef complex<double> C;
int main(int argc,char**argv){
  double eps=atof(argv[1]), dt=atof(argv[2]), Tf=atof(argv[3]); int only=argc>4?atoi(argv[4]):-1;
  const double g11=1.0,g12=-0.3473205,g22=1.3129498,lam=1.0;
  int base[6][2]={{3,1},{-1,2},{-2,-3},{2,-1},{1,3},{-3,-2}};
  for(int cas=0;cas<=9;cas++){ if(only>=0&&cas!=only) continue;
    vector<pair<int,int>> m; for(auto&b:base) m.push_back({b[0],b[1]});
    int cnt=0; double Dmiss=0;
    for(int c=0;c<3;c++)for(int k=3;k<6;k++){ cnt++; pair<int,int> l={-base[c][0]-base[k][0],-base[c][1]-base[k][1]};
      if(cnt!=cas) m.push_back(l);
      else { int i=(c+1)%3,j=(c+2)%3; double a1=base[i][0]-base[k][0],a2=base[i][1]-base[k][1],b1=base[j][0]-base[k][0],b2=base[j][1]-base[k][1];
             Dmiss=g11*a1*b1+g12*(a1*b2+a2*b1)+g22*a2*b2; } }
    int M=m.size(); vector<double> om(M); for(int a=0;a<M;a++) om[a]=g11*m[a].first*m[a].first+2*g12*m[a].first*m[a].second+g22*m[a].second*m[a].second;
    struct Q{int n,l,a,b;double w;}; vector<Q> q; double minO=1e9;
    for(int n=0;n<M;n++)for(int l=0;l<M;l++)for(int a=0;a<M;a++)for(int b=a;b<M;b++)
      if(m[n].first+m[l].first==m[a].first+m[b].first && m[n].second+m[l].second==m[a].second+m[b].second){
        q.push_back({n,l,a,b,(a==b?1.0:2.0)}); if(!((n==a&&l==b)||(n==b&&l==a))) minO=min(minO,fabs(om[n]+om[l]-om[a]-om[b])); }
    int nq=q.size(); vector<double> Om(nq); for(int i=0;i<nq;i++) Om[i]=om[q[i].n]+om[q[i].l]-om[q[i].a]-om[q[i].b];
    // interaction picture: v_n = exp(-i om_n t) a_n ; a_n' = -i lam sum w e^{i Om t} conj(a_l) a_a a_b ; phases advanced by exact half steps
    vector<C> ph(nq,1.0),hs(nq); for(int i=0;i<nq;i++) hs[i]=exp(C(0,Om[i]*dt/2));
    vector<C> v(M,0.0); for(int a=0;a<6;a++) v[a]=eps; v[0]*=C(0,1);
    auto rhs=[&](const vector<C>&x,const vector<C>&p,vector<C>&r){ fill(r.begin(),r.end(),C(0)); for(int i=0;i<nq;i++) r[q[i].n]+=q[i].w*p[i]*conj(x[q[i].l])*x[q[i].a]*x[q[i].b]; for(auto&z:r) z*=C(0,-lam); };
    vector<C> k1(M),k2(M),k3(M),k4(M),y(M),p2(nq),p3(nq);
    long steps=(long)llround(Tf/dt); long win=(long)llround(200.0/dt); vector<double> av(6,0.0),first(6,0.0); double big=0; long nw=0;
    for(long s=0;s<steps;s++){
      if(s%5000==0) for(int i=0;i<nq;i++) ph[i]=exp(C(0,fmod(Om[i]*(double)s*dt,2*M_PI)));
      for(int i=0;i<nq;i++){ p2[i]=ph[i]*hs[i]; p3[i]=p2[i]*hs[i]; }
      rhs(v,ph,k1); for(int a=0;a<M;a++) y[a]=v[a]+0.5*dt*k1[a];
      rhs(y,p2,k2); for(int a=0;a<M;a++) y[a]=v[a]+0.5*dt*k2[a];
      rhs(y,p2,k3); for(int a=0;a<M;a++) y[a]=v[a]+dt*k3[a];
      rhs(y,p3,k4); for(int a=0;a<M;a++) v[a]+=dt/6*(k1[a]+2.0*k2[a]+2.0*k3[a]+k4[a]);
      ph.swap(p3);
      for(int a=0;a<6;a++) av[a]+=norm(v[a]);
      if((s+1)%win==0){ for(int a=0;a<6;a++){ av[a]/=win; if(nw==0) first[a]=av[a]; big=max(big,fabs(av[a]-first[a])); av[a]=0; } nw++; }
    }
    double mass=0; for(auto&z:v) mass+=norm(z);
    double coef=cas? 2*lam*lam/Dmiss:0; // coefficient of the sextic monomial if one inner mode is missing (all: 0)
    printf("eps %.4f case %d modes %d quadruples %d min|Omega| %.3f : max change/eps^3 = %.4f   pendulum prediction %.4f   mass error %.1e\n",
      eps,cas,M,nq,minO,big/(eps*eps*eps),cas? 2*sqrt(fabs(coef)/3/2):0.0,fabs(mass-6*eps*eps));
    fflush(stdout);
  }
}
