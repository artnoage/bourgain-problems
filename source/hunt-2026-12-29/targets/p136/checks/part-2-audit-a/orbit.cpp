// Resonant model h0+eta*h1 in slow time s=eta*t, modes |n|<=M, all resonant sextuples with random coefficients |c|<=1 (class P(C0)).
// 6th order composition (Yoshida) of exact h0 flow and RK4 for eta*h1.  Reports sup|J(s)-J(0)|_2 and energy error.
#include <bits/stdc++.h>
using namespace std; typedef complex<double> C; const C I(0,1);
int M,n; double lam=1.0; struct T{int a[3],b[3];C c;}; vector<T> H;
mt19937_64 g(5);
double U(){return uniform_real_distribution<double>(-1,1)(g);} double G(){return normal_distribution<double>(0,1)(g);}
void build(int mode){ map<pair<int,int>,vector<array<int,3>>> by;
  for(int a=-M;a<=M;a++)for(int b=a;b<=M;b++)for(int c=b;c<=M;c++) by[{a+b+c,a*a+b*b+c*c}].push_back({a+M,b+M,c+M});
  for(auto&p:by){auto&l=p.second; for(size_t i=0;i<l.size();i++)for(size_t j=i+1;j<l.size();j++){ T t; for(int k=0;k<3;k++){t.a[k]=l[i][k];t.b[k]=l[j][k];}
     if(mode==0){double ph=M_PI*U(); t.c=polar(1.0,ph);} else t.c=1.0; H.push_back(t);} } }
double E1(const vector<C>&v){double s=0; for(auto&t:H){C x=t.c*v[t.a[0]]*v[t.a[1]]*v[t.a[2]]*conj(v[t.b[0]]*v[t.b[1]]*v[t.b[2]]); s+=2*x.real();} return s;}
double E0(const vector<C>&v){double m=0,q=0; for(auto&z:v){double j=norm(z);m+=j;q+=j*j;} return lam*m*m-lam/2*q;}
void f(const vector<C>&v,vector<C>&d,double eta){ fill(d.begin(),d.end(),C(0));
  for(auto&t:H){ C va=v[t.a[0]]*v[t.a[1]]*v[t.a[2]], vb=v[t.b[0]]*v[t.b[1]]*v[t.b[2]];
    // H1 = c va conj(vb) + conj(c) vb conj(va)
    C p=t.c*va,q=conj(t.c)*vb;
    d[t.b[0]]+=p*conj(v[t.b[1]]*v[t.b[2]]); d[t.b[1]]+=p*conj(v[t.b[0]]*v[t.b[2]]); d[t.b[2]]+=p*conj(v[t.b[0]]*v[t.b[1]]);
    d[t.a[0]]+=q*conj(v[t.a[1]]*v[t.a[2]]); d[t.a[1]]+=q*conj(v[t.a[0]]*v[t.a[2]]); d[t.a[2]]+=q*conj(v[t.a[0]]*v[t.a[1]]); }
  for(auto&z:d) z*=-I*eta; }
void A(vector<C>&v,double h){double m=0; for(auto&z:v)m+=norm(z); for(auto&z:v) z*=polar(1.0,-h*(2*lam*m-lam*norm(z)));}
void B(vector<C>&v,double h,double eta){ static vector<C>k1,k2,k3,k4,w; int N=v.size(); k1.resize(N);k2.resize(N);k3.resize(N);k4.resize(N);w.resize(N);
  f(v,k1,eta); for(int i=0;i<N;i++)w[i]=v[i]+h/2*k1[i]; f(w,k2,eta); for(int i=0;i<N;i++)w[i]=v[i]+h/2*k2[i]; f(w,k3,eta); for(int i=0;i<N;i++)w[i]=v[i]+h*k3[i]; f(w,k4,eta);
  for(int i=0;i<N;i++) v[i]+=h/6*(k1[i]+2.0*k2[i]+2.0*k3[i]+k4[i]);}
int main(int c,char**a){ M=atoi(a[1]); int cm=atoi(a[2]); double eta=atof(a[3]); double K=atof(a[4]); int type=atoi(a[5]); int seed=atoi(a[6]); double ds=atof(a[7]); n=2*M+1; build(cm); g.seed(seed);
  vector<C> v(n);
  for(int i=0;i<n;i++){int k=i-M; double r; 
    if(type==0) r=sqrt(fabs(G()))/pow(1+abs(k),1.6);            // generic H1 data
    else if(type==1) r=1.0;                                       // flat = totally resonant
    else if(type==2) r=sqrt(1.0+0.5*sqrt(eta)*G());               // near totally resonant
    else r= (abs(k)<=M/2)?1.0:1.0/pow(1+abs(k)-M/2,1.0);          // resonant core with tail
    v[i]=r*polar(1.0,M_PI*U()); }
  double h1=0; for(int i=0;i<n;i++){int k=i-M; h1+=(1+k*k)*norm(v[i]);} 
  double sc=1; if(type==0) sc=1/sqrt(h1); else {double m=0; for(auto&z:v)m+=norm(z); sc=1/sqrt(m);} for(auto&z:v)z*=sc; h1*=sc*sc;
  vector<double>J0(n); for(int i=0;i<n;i++)J0[i]=norm(v[i]); double e0=E0(v)+eta*E1(v);
  const double w1=-1.17767998417887,w2=0.235573213359357,w3=0.784513610477560,w0=1-2*(w1+w2+w3); double w[7]={w3,w2,w1,w0,w1,w2,w3};
  long S=(long)(K/eta/ds); double sup=0; vector<double> marks={0.01,0.1,0.3,1,3,10,30,100}; size_t mk=0; printf("M=%d #harm=%zu coef=%d eta=%g type=%d seed=%d |v|_1=%.3f :",M,2*H.size(),cm,eta,type,seed,sqrt(h1));
  for(long k=1;k<=S;k++){ for(int j=0;j<7;j++){A(v,w[j]*ds/2);B(v,w[j]*ds,eta);A(v,w[j]*ds/2);} double d=0; for(int i=0;i<n;i++){double x=norm(v[i])-J0[i];d+=x*x;} sup=max(sup,sqrt(d));
    if(mk<marks.size()&&k*ds>=marks[mk]/eta){printf(" [s=%g/eta sup=%.3e]",marks[mk],sup);mk++;} }
  printf(" energy err %.1e  sup/sqrt(eta)=%.3f\n",fabs(E0(v)+eta*E1(v)-e0),sup/sqrt(eta)); }
