// Lower bounds (alternating maximisation) for the norm of the interval maximal operator M(S,w,H) of Section 5
// on l^2(Z/M), M = kappa*H (kappa points of G_M per grid interval). Since theta is free and I is any subinterval of
// [-1/H,1/H], M f(x) = max over arcs A of length <= 2/H of |sum_eta w_eta int_{eta+A} f^(xi) e(x xi)|.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef complex<double> C; typedef long long ll;
ll G(ll a,ll b){return b?G(b,a%b):a;}
bool sqfree(ll n){for(ll p=2;p*p<=n;p++) if(n%(p*p)==0) return false; return true;}
mt19937_64 rng(5);
int main(int c,char**v){
  int R=atoi(v[1]), fam=atoi(v[2]); double ex=atof(v[3]); int kap=atoi(v[4]); int starts=atoi(v[5]), iters=atoi(v[6]); int sub=atoi(v[7]);
  ll H=ceil(pow(R,ex)), M=kap*H; vector<ll> k; vector<C> w; double A0=0;
  for(ll q=R;q<2*R;q++){ if((fam==1||fam==3)&&!sqfree(q)) continue; for(ll a=0;a<q;a++) if(G(a,q)==1){ C s=0; for(ll n=0;n<q;n++){ ll P= fam<2? n*n%q : (n*n%q*n)%q; s+=polar(1.0,2*M_PI*(double)(a*P%q)/q);} s/=(double)q; w.push_back(s); A0=max(A0,abs(s)); k.push_back(llround((double)a*M/q)); }}
  int n=k.size(), Lmax=2*kap; normal_distribution<double> N; double best=0; int X=M/sub;
  vector<C> ph(M); for(ll i=0;i<M;i++) ph[i]=polar(1.0,2*M_PI*(double)i/M);
  for(int st=0;st<starts;st++){ vector<C> a(M); for(auto&t:a) t=(st==1?0.05:1.0)*C(N(rng),N(rng));
    if(st==1) for(int i=0;i<n;i++) for(int j=-kap/2;j<=kap/2;j++) a[((k[i]+j)%M+M)%M]=1;              // mass near the centres
    if(st==2) for(ll i=0;i<M;i++){ a[i]*=0.02; } if(st==2) for(ll j=0;j<2*R-1;j++) a[(llround((double)j*M/(2*R-1)))%M]=1;   // a subgroup of order 2R-1
    if(st==3) for(auto&t:a) t=1; 
    double nn=0; for(auto&t:a)nn+=norm(t); nn=sqrt(nn); for(auto&t:a)t/=nn; double old=0,val=0;
    for(int it=0;it<iters;it++){ vector<C> b(M,0); double tot=0;
      #pragma omp parallel
      { vector<C> bl(M,0), g(M+Lmax), F(M+Lmax+1), P(M+Lmax+1); double tl=0;
        #pragma omp for schedule(dynamic,4)
        for(int xi=0;xi<X;xi++){ ll x=xi*(ll)sub; for(ll i=0;i<M;i++) g[i]=a[i]*ph[(i*x)%M];
          for(ll i=0;i<M;i++) F[i]=0;
          for(int e=0;e<n;e++){ double wr=w[e].real(),wi=w[e].imag(); ll s=k[e]; for(ll i=0;i<M-s;i++){ F[i]+=C(g[i+s].real()*wr-g[i+s].imag()*wi,g[i+s].real()*wi+g[i+s].imag()*wr);} for(ll i=M-s;i<M;i++){ ll t=i+s-M; F[i]+=C(g[t].real()*wr-g[t].imag()*wi,g[t].real()*wi+g[t].imag()*wr);} }
          P[0]=0; for(ll i=0;i<M+Lmax;i++) P[i+1]=P[i]+F[i%M];
          double bb=-1; ll bi=0; int bL=1; C by; for(int L=1;L<=Lmax;L++) for(ll i=0;i<M;i++){ C d=P[i+L]-P[i]; double q=norm(d); if(q>bb){bb=q;bi=i;bL=L;by=d;} }
          tl+=bb; for(int e=0;e<n;e++) for(int j=0;j<bL;j++){ ll t=(bi+j+k[e])%M; bl[t]+=conj(w[e]*ph[(t*x)%M])*by; } }
        #pragma omp critical
        { tot+=tl; for(ll i=0;i<M;i++) b[i]+=bl[i]; } }
      val=sqrt(tot/X); double nw=0; for(auto&t:b)nw+=norm(t); nw=sqrt(nw); for(ll i=0;i<M;i++) a[i]=b[i]/nw; if(val<old*(1+1e-4)&&it>4)break; old=val; }
    best=max(best,val); }
  printf("R=%d fam=%d H=%lld M=%lld |S|=%d max|w|=%.3f: norm >= %.4f ; *R^(1/4)=%.3f\n",R,fam,H,M,n,A0,best,best*pow(R,.25)); fflush(stdout);
}
