// Lower bounds (local maxima by alternating maximisation) for the norm in Proposition 4.1.
// mode 0: input supported on S_R (one translate), Lambda = S_R - S_R, x in J=[0,H_R) (or a random sample of it)
// mode 1: input on the full group G_Q, Q = lcm(R..2R-1), Lambda = G_Q
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef complex<double> C; typedef long long ll;
ll G(ll a,ll b){return b?G(b,a%b):a;}
int fam; mt19937_64 rng(7);
map<ll,array<ll,4>> pol;
bool sqfree(ll n){for(ll p=2;p*p<=n;p++) if(n%(p*p)==0) return false; return true;}
C Gam(ll a,ll q){ // (1/q) sum e(a P(n)/q), P = n^2 (fam 0,1), or fixed cubic n^3+n (fam 2), direct
  C s=0; for(ll n=0;n<q;n++){ ll v= fam<2 ? n*n%q : (n*n%q*n+n)%q; s+=polar(1.0,2*M_PI*(double)((a*v)%q)/q);} return s/(double)q;}
int main(int c,char**v){
  int R=atoi(v[1]); fam=atoi(v[2]); int mode=atoi(v[3]); int nx=atoi(v[4]); int starts=atoi(v[5]); int iters=atoi(v[6]);
  vector<pair<ll,ll>> S; vector<C> g;
  for(ll q=R;q<2*R;q++){ if(fam!=0 && !sqfree(q)) continue; for(ll a=0;a<q;a++) if(G(a,q)==1){S.push_back({a,q}); g.push_back(Gam(a,q));}}
  int n=S.size(); ll H=ceil(pow(R,3.001));
  vector<vector<pair<int,C>>> L; vector<double> freq; // lists for each lambda
  if(mode==0){ map<pair<ll,ll>,int> id; for(int i=0;i<n;i++)for(int j=0;j<n;j++){ // lambda = S_i - S_j ; xi = S_i, eta=S_j
      ll num=S[i].first*S[j].second-S[j].first*S[i].second, den=S[i].second*S[j].second; num%=den; if(num<0)num+=den; ll d=G(num,den); if(num==0){d=den;} num/=d;den/=d;
      auto k=make_pair(num,den); auto it=id.find(k); int t; if(it==id.end()){t=L.size(); id[k]=t; L.push_back({});} else t=it->second; L[t].push_back({i,g[j]});}
    for(auto&s:S) freq.push_back((double)s.first/s.second);
  } else { ll Q=1; for(ll q=R;q<2*R;q++) if(fam==0||sqfree(q)) Q=Q/G(Q,q)*q; L.resize(Q); for(ll l=0;l<Q;l++){ for(int j=0;j<n;j++){ ll t=(l+S[j].first*(Q/S[j].second))%Q; L[l].push_back({(int)t,g[j]}); } }
    for(ll k=0;k<Q;k++) freq.push_back((double)k/Q); }
  int m=freq.size(); vector<ll> xs; if(nx<=0||nx>=H){for(ll x=0;x<H;x++)xs.push_back(x);} else {set<ll> s; while((int)s.size()<nx) s.insert(rng()%H); xs.assign(s.begin(),s.end());}
  int X=xs.size(); double best=0; normal_distribution<double> N; 
  for(int st=0;st<starts;st++){
    vector<C> z(m); 
    if(st==0) for(auto&t:z)t=1; 
    else if(st==1){ // concentrate on one large subgroup-type set: a single denominator
      int cnt=0; for(int i=0;i<m;i++) z[i]=0; if(mode==0){ ll q0=2*R-1; while(fam!=0&&!sqfree(q0))q0--; for(int i=0;i<m;i++) if(S[i].second==q0) z[i]=C(N(rng),N(rng)); for(int i=0;i<m;i++) z[i]+=0.01*C(N(rng),N(rng)); } else for(auto&t:z)t=C(N(rng),N(rng)); }
    else if(st==2){ for(auto&t:z)t=0.02*C(N(rng),N(rng)); z[rng()%m]=1; }
    else if(st==3 && mode==0){ // centre on an intersection with many elements
      size_t b=0,bi=0; for(size_t t=0;t<L.size();t++){ if((int)L[t].size()<n && L[t].size()>b){b=L[t].size();bi=t;}} for(auto&t:z)t=0.01*C(N(rng),N(rng)); for(auto&pr:L[bi]) z[pr.first]=C(N(rng),N(rng)); }
    else for(auto&t:z)t=C(N(rng),N(rng));
    double nn=0; for(auto&t:z)nn+=norm(t); nn=sqrt(nn); for(auto&t:z)t/=nn; double old=0,val=0;
    for(int it=0;it<iters;it++){
      vector<C> w(m,0); double tot=0;
      #pragma omp parallel
      { vector<C> wl(m,0), t(m), E(m); double tl=0;
        #pragma omp for schedule(dynamic,8)
        for(int k=0;k<X;k++){ double x=xs[k]; for(int i=0;i<m;i++){ double ph=freq[i]*x; ph-=floor(ph); E[i]=polar(1.0,2*M_PI*ph); t[i]=z[i]*E[i]; }
          double b=-1; int bi=0; C by=0; for(size_t l=0;l<L.size();l++){ double re=0,im=0; for(auto&p:L[l]){ const C&u=t[p.first]; re+=u.real()*p.second.real()-u.imag()*p.second.imag(); im+=u.real()*p.second.imag()+u.imag()*p.second.real(); } double a=re*re+im*im; if(a>b){b=a;bi=l;by=C(re,im);} }
          tl+=b; for(auto&p:L[bi]) wl[p.first]+=conj(p.second*E[p.first])*by; }
        #pragma omp critical
        { tot+=tl; for(int i=0;i<m;i++) w[i]+=wl[i]; } }
      val=sqrt(tot/X); double nw=0; for(auto&t:w)nw+=norm(t); nw=sqrt(nw); for(int i=0;i<m;i++) z[i]=w[i]/nw; if(val<old*(1+1e-5)&&it>5)break; old=val; }
    // describe the maximiser
    if(val>best){best=val;} 
    double top=0; map<ll,double> byq; if(mode==0) for(int i=0;i<m;i++) byq[S[i].second]+=norm(z[i]); ll bq=0; for(auto&p:byq) if(p.second>top){top=p.second;bq=p.first;}
    if(mode==0) fprintf(stderr,"   start %d: %.4f  (largest mass at denominator %lld: %.2f)\n",st,val,bq,top); else fprintf(stderr,"   start %d: %.4f\n",st,val);
  }
  printf("R=%d fam=%d mode=%d |S_R|=%d #lambda=%zu |J|=%lld X=%d : norm >= %.4f ; *R^(1/4)=%.3f ; *R^(1/8)=%.3f\n",R,fam,mode,n,L.size(),H,X,best,best*pow(R,.25),best*pow(R,.125));
}
