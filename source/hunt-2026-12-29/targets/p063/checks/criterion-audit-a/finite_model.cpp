// Finite model of Theorem A on Z/n with normalised counting measure (every integral is a mean), E = Z/n or a subset.
// Low frequencies = {|xi| < N}: Q = Fourier multiplier min(|xi|/N,1), N=1: Q = 1 - mean.
//   LQ  = sup_{|f|,|g|<=1} ||Q^{1/2} T(f,g)||   (this replaces tail(N); alternating maximisation, many starts: a LOWER bound for LQ)
//   eta = sup_S ||D(.;S)|| / |S|^{1/2}          (exhaustive over all 2^n - 1 non-empty sets S: exact)
//   gam = sup_{S,s in window} ||m_S(.,s)-m_S(.,0)|| / |S|^{1/2} (exhaustive)
// Exact inequality (2.2-2.4): eta <= |E|^{1/2} LQ.   Second derivation: LQ <= 4 pi (1+A)((2m+1) eta^{1/3} + 2^{1-m}), A^2 = max(C_E,1)|E|.
// Usage: finite_model n N trials seed mode      mode 0: random families, 1: hill climbing for LQ/eta^{1/2}, 2: LQ/eta^{1/3}
#include <bits/stdc++.h>
#include <complex>
using namespace std; typedef complex<double> C; typedef vector<C> V; typedef vector<int> VI;
static mt19937_64 rng;
static double U(){ return uniform_real_distribution<double>(0,1)(rng);} static double Gs(){ return normal_distribution<double>(0,1)(rng);}
int n; double N; vector<double> q; // kernel of Q as circulant q[d]
void makeQ(){ q.assign(n,0); for(int d=0;d<n;d++){ double s=0; for(int k=0;k<n;k++){ int x=min(k,n-k); s+=min(x/N,1.0)*cos(2*M_PI*k*d/n);} q[d]=s/n; } }
V Qa(const V&u){ V r(n); for(int x=0;x<n;x++){ C s=0; for(int d=0;d<n;d++) s+=q[d]*u[(x-d+n)%n]; r[x]=s;} return r; }
double nrm(const V&u){ double s=0; for(auto&c:u) s+=norm(c); return sqrt(s/n);} void scl(V&u){ double a=nrm(u); if(a>0) for(auto&c:u) c/=a; }
struct Map{ VI E, b; };
V T(const Map&M,const V&f,const V&g){ V r(n); for(int x=0;x<n;x++){ C s=0; for(int y=0;y<n;y++) if(M.E[y]) s+=f[(x+y+M.b[y])%n]*g[(x+y)%n]; r[x]=s/(double)n;} return r; }
double LQ(const Map&M,int starts,int iters){ double best=0; for(int st=0;st<starts;st++){ V f(n),g(n); 
    int ty=st%3; for(int i=0;i<n;i++){ f[i]=C(Gs(),Gs()); g[i]=C(Gs(),Gs()); if(ty==1){ if(U()<.6) f[i]=0; if(U()<.6) g[i]=0; } if(ty==2){ f[i]=(U()<.5); g[i]=(U()<.5);} }
    f[rng()%n]+=1; g[rng()%n]+=1; scl(f); scl(g); double val=0,old=-1;
    for(int it=0;it<iters;it++){ V t=T(M,f,g), h=Qa(t); double v=0; for(int x=0;x<n;x++) v+=(h[x]*conj(t[x])).real(); v=sqrt(max(v/n,0.0)); val=v; if(v-old<1e-10&&it>5) break; old=v;
      // maximise Re <T(f,g),h> over f then g
      V F(n); for(int x=0;x<n;x++) for(int y=0;y<n;y++) if(M.E[y]) F[(x+y+M.b[y])%n]+=conj(g[(x+y)%n])*h[x]; if(nrm(F)==0) break; scl(F); f=F;
      t=T(M,f,g); h=Qa(t); V H(n); for(int x=0;x<n;x++) for(int y=0;y<n;y++) if(M.E[y]) H[(x+y)%n]+=conj(f[(x+y+M.b[y])%n])*h[x]; if(nrm(H)==0) break; scl(H); g=H; }
    best=max(best,val);} return best; }
// exhaustive over S (bit masks)
void sets(const Map&M,double&eta,unsigned&Sb,double&gam,int win){ eta=0;gam=0;Sb=0; VI ys; for(int y=0;y<n;y++) if(M.E[y]) ys.push_back(y);
  for(unsigned S=1;S<(1u<<n);S++){ int c=__builtin_popcount(S); vector<double> u(n,0),Qu(n); for(int y:ys) u[y]=(S>>M.b[y])&1; 
    for(int x=0;x<n;x++){ double s=0; for(int d=0;d<n;d++) s+=q[d]*u[(x-d+n)%n]; Qu[x]=s; }
    double s2=0; vector<double> g2(win+1,0); for(int z=0;z<n;z++){ double d=0; vector<double> dm(win+1,0); for(int y:ys) if((S>>((M.b[y]+z)%n))&1){ d+=Qu[(y-z+n)%n]; double u0=u[(y-z+n)%n]; for(int s=1;s<=win;s++) dm[s]+=u[(y-z+s+n)%n]-u0; } 
       s2+=d*d; for(int s=1;s<=win;s++) g2[s]+=dm[s]*dm[s]; }
    double e=sqrt(s2/(double)n/n/n/((double)c/n)); if(e>eta){eta=e;Sb=S;} for(int s=1;s<=win;s++) gam=max(gam,sqrt(g2[s]/(double)n/n/n/((double)c/n))); } }
int CE(const Map&M){ VI c(n,0); int r=0; for(int y=0;y<n;y++) if(M.E[y]) r=max(r,++c[(y+M.b[y])%n]); return r; }
Map rnd(int kind){ Map M; M.E.assign(n,1); M.b.assign(n,0); int a=rng()%n,b=rng()%n,c=rng()%n; int p=max(2,(int)(rng()%n)); 
  for(int y=0;y<n;y++) switch(kind){ case 0: M.b[y]=rng()%n; break; case 1: M.b[y]=(a*y+b)%n; break; case 2: M.b[y]=(a*y*y+b*y+c)%n; break; case 3: M.b[y]=(rng()%2)?a:b; break; case 4: M.b[y]=(a*((y%p)*(y%p)%p))%n; break; case 5: M.b[y]=c; break; case 6: M.b[y]=(y<n/2)?(a*y)%n:(b*y+c)%n; break; case 7: M.b[y]=(a*((y*y)%n)+ (rng()%4==0))%n; break; }
  if(rng()%3==0) for(int y=0;y<n;y++) if(U()<.3) M.E[y]=0; int cnt=0; for(int x:M.E) cnt+=x; if(!cnt) M.E[0]=1; return M; }
int main(int c,char**v){ n=atoi(v[1]); N=atof(v[2]); int tr=atoi(v[3]); rng.seed(atoi(v[4])); int mode=atoi(v[5]); makeQ();
  const char*nm[]={"random","affine","quadratic","two values","squares mod p","constant","two affine","quadr+noise"};
  if(mode==0){ printf("n=%d N=%g\n%-14s %3s %6s %9s %9s %9s %9s %9s %9s\n",n,N,"family","C_E","|E|","LQ","eta","gam","eta/LQ","LQ/eta^.5","LQ/eta^(1/3)"); double w1=0,w2=0,w3=0; 
    for(int t=0;t<tr;t++){ int k=t%8; Map M=rnd(k); double L=LQ(M,24,200),e,g; unsigned S; sets(M,e,S,g,n/2); int ce=CE(M); double me=0; for(int x:M.E) me+=x; me/=n; if(L<1e-9){ L=0; }
      double r1=L>0?e/L/sqrt(me):0; w1=max(w1,r1); if(e>1e-12){ w2=max(w2,L/sqrt(e)); w3=max(w3,L/cbrt(e)); } if(e<1e-12&&L>1e-6) printf("!!! eta=0 but LQ=%g\n",L);
      if(t<24) printf("%-14s %3d %6.3f %9.5f %9.5f %9.5f %9.4f %9.4f %9.4f\n",nm[k],ce,me,L,e,g,L>0?e/L:0,e>1e-12?L/sqrt(e):0,e>1e-12?L/cbrt(e):0); }
    printf("max eta/(|E|^.5 LQ) = %.5f (must be <= 1 up to the error of LQ);  max LQ/eta^{1/2} = %.4f;  max LQ/eta^{1/3} = %.4f\n",w1,w2,w3); }
  else { double p=mode==1?.5:1./3; double best=0; Map B; for(int rs=0;rs<6;rs++){ Map M=rnd(rng()%8); auto F=[&](const Map&X,double&L,double&e){ double g; unsigned S; L=LQ(X,9,80); sets(X,e,S,g,0); return e>1e-12? L/pow(e,p):0.; }; double L,e; double cur=F(M,L,e);
      for(int t=0;t<tr;t++){ Map X=M; int y=rng()%n; if(U()<.25) X.E[y]^=1; else X.b[y]=rng()%n; int cnt=0; for(int x:X.E) cnt+=x; if(!cnt) continue; double L2,e2; double w=F(X,L2,e2); if(w>=cur){cur=w;M=X;L=L2;e=e2;} } if(cur>best){best=cur;B=M;} }
    double g,e; unsigned S; double L=LQ(B,60,400); sets(B,e,S,g,0); printf("n=%d N=%g mode %d: max found LQ/eta^p = %.4f  (LQ=%.5f eta=%.5f C_E=%d) E,beta:",n,N,mode,L/pow(e,p),L,e,CE(B)); for(int y=0;y<n;y++) if(B.E[y]) printf(" %d:%d",y,B.b[y]); puts(""); }
}
