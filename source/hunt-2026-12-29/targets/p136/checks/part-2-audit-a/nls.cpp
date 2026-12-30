// i u_t = -u_xx + lam|u|^2u + mu|u|^4u + nu|u|^6u on the circle; split step, 6th order Yoshida composition, Nx=2^p points; actions I_n=|u_n|^2.
// prints sup_{[0,t]} |I(t)-I(0)|_{l2}/eps^2 and sup sum <n>^2|I_n(t)-I_n(0)|/eps^2 at t = marks*eps^-4
#include <bits/stdc++.h>
using namespace std; typedef complex<double> C;
int N; vector<C> tw; vector<int> rv;
void init(){tw.resize(N/2);for(int i=0;i<N/2;i++)tw[i]=polar(1.0,-2*M_PI*i/N);rv.resize(N);int lg=__builtin_ctz(N);for(int i=0;i<N;i++){int r=0;for(int b=0;b<lg;b++)if(i>>b&1)r|=1<<(lg-1-b);rv[i]=r;}}
void fft(vector<C>&a,bool inv){for(int i=0;i<N;i++)if(i<rv[i])swap(a[i],a[rv[i]]);for(int L=2;L<=N;L<<=1){int s=N/L;for(int i=0;i<N;i+=L)for(int j=0;j<L/2;j++){C w=tw[j*s];if(inv)w=conj(w);C x=a[i+j],y=a[i+j+L/2]*w;a[i+j]=x+y;a[i+j+L/2]=x-y;}}}
int main(int c,char**a){ N=atoi(a[1]); double eps=atof(a[2]),lam=atof(a[3]),mu=atof(a[4]),nu=atof(a[5]); double K=atof(a[6]); int type=atoi(a[7]),seed=atoi(a[8]); double dt=atof(a[9]); init(); mt19937_64 g(seed); uniform_real_distribution<double> U(-1,1);
  vector<C>u(N,0); auto idx=[&](int k){return (k+N)%N;}; 
  int R=3; double h=0; for(int k=-N/4;k<=N/4;k++){ double r=0; if(type==0) r=abs(k)<=R?1:0; else if(type==1) r=exp(-0.5*abs(k)); else r=(abs(k)<=R?1:pow(1.0+abs(k)-R,-1.6)); C z=r*polar(1.0,M_PI*U(g)); u[idx(k)]=z; h+=(1+k*k)*norm(z);} for(auto&z:u) z*=eps/sqrt(h);
  vector<double>I0(N); for(int i=0;i<N;i++) I0[i]=norm(u[i]); 
  const double w1=-1.17767998417887,w2=0.235573213359357,w3=0.784513610477560,w0=1-2*(w1+w2+w3); double w[7]={w3,w2,w1,w0,w1,w2,w3};
  vector<vector<C>> ph(8,vector<C>(N)); double lc[8]; lc[0]=w[0]/2; for(int j=1;j<7;j++)lc[j]=(w[j-1]+w[j])/2; lc[7]=w[6]/2;
  for(int j=0;j<8;j++)for(int i=0;i<N;i++){int k=i<=N/2?i:i-N; ph[j][i]=polar(1.0,-lc[j]*dt*k*k);} 
  auto energy=[&](){double s=0; for(int i=0;i<N;i++){int k=i<=N/2?i:i-N; s+=k*k*norm(u[i]);} vector<C>x=u; fft(x,true); double q=0; for(auto&z:x){double r=norm(z); q+=lam/2*r*r+mu/3*r*r*r+nu/4*r*r*r*r;} return s+q/N;};
  double e0=energy(); long S=(long)(K/pow(eps,4)/dt); double s2=0,sw=0; vector<double>mk={eps,0.1,0.3,1,3,10,30,100,300}; sort(mk.begin(),mk.end()); size_t m=0;
  printf("N=%d eps=%g lam=%g mu=%g nu=%g type=%d seed=%d dt=%g:",N,eps,lam,mu,nu,type,seed,dt);
  for(long k=1;k<=S;k++){ for(int i=0;i<N;i++)u[i]*=ph[0][i]; for(int j=0;j<7;j++){ fft(u,true); double H=w[j]*dt; for(auto&z:u){double r=norm(z); z*=polar(1.0/N,-H*r*(lam+r*(mu+r*nu)));} fft(u,false); for(int i=0;i<N;i++)u[i]*=ph[j+1][i]; }
    if(k%4==0||k<1000){double d=0,e=0; for(int i=0;i<N;i++){int q=i<=N/2?i:i-N; double x=norm(u[i])-I0[i]; d+=x*x; e+=(1+q*q)*fabs(x);} s2=max(s2,sqrt(d)); sw=max(sw,e);} 
    while(m<mk.size()&&k*dt*pow(eps,4)>=mk[m]){printf(" [t=%.3g/eps^4: %.3e, %.3e]",mk[m],s2/eps/eps,sw/eps/eps);m++;} }
  printf(" energy drift %.1e; sup/eps=%.3f\n",fabs(energy()-e0)/fabs(e0),s2/eps/eps/eps); }
