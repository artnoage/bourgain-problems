// Size of Theta_L(v)=sum_{kappa: |q1|>L} prod |v_{q_i}|  and  Psi_B(v)=sum_{|q1|>B} <q1>^2 prod|v_{q_i}|   (Lemma 8.1(ii), (8.2)).
// For every L we maximise Theta_L over the ball ||v||_1<=3 by the power-type iteration v_n <- normalise( dTheta/dv_n / <n>^2 ) from random starts,
// and print L^3 sup Theta_L, and the ratio with the right side  m_{L/2} m_{sqrt L/5} + m_{L/8}^{3/2}.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cmath>
#include <random>
#include <omp.h>
using namespace std;
struct S{short q[6]; short x;};
int main(int argc,char**argv){
  int X=atoi(argv[1]); vector<S> list;
  #pragma omp parallel
  { vector<S> loc; struct T{int q; short a,b,c;}; vector<T> v;
    #pragma omp for schedule(dynamic,4)
    for(int s=-3*X;s<=3*X;s++){ v.clear();
      for(int a=-X;a<=X;a++)for(int b=a;b<=X;b++){int c=s-a-b; if(c<b)break; if(c>X)continue; v.push_back({a*a+b*b+c*c,(short)a,(short)b,(short)c});}
      sort(v.begin(),v.end(),[](const T&x,const T&y){return x.q<y.q;});
      size_t i=0; while(i<v.size()){size_t j=i;while(j<v.size()&&v[j].q==v[i].q)j++;
        for(size_t p=i;p<j;p++)for(size_t r=p+1;r<j;r++){S t; t.q[0]=v[p].a;t.q[1]=v[p].b;t.q[2]=v[p].c;t.q[3]=v[r].a;t.q[4]=v[r].b;t.q[5]=v[r].c;int m=0;for(int u=0;u<6;u++)m=max(m,abs((int)t.q[u]));t.x=m;loc.push_back(t);} i=j;}
    }
    #pragma omp critical
    list.insert(list.end(),loc.begin(),loc.end());
  }
  fprintf(stderr,"%zu sextuples\n",list.size());
  mt19937 rng(1); uniform_real_distribution<double> U(0,1);
  int N=2*X+1;
  for(int L=8;L<=X/2;L*=2){
    double bestT=0,bestRatio=0; vector<double> bv;
    for(int st=0;st<6;st++){
      vector<double> v(N); for(int n=-X;n<=X;n++){double w=sqrt(1.0+n*n); v[n+X]=(st==0?pow(w,-1.6):st==1?pow(w,-2.0):U(rng)*pow(w,-1.5));}
      double val=0;
      for(int it=0;it<60;it++){
        double nr=0; for(int n=-X;n<=X;n++) nr+=(1.0+n*n)*v[n+X]*v[n+X]; nr=3/sqrt(nr); for(auto&z:v) z*=nr;
        vector<double> g(N,0.0); val=0;
        #pragma omp parallel
        { vector<double> gl(N,0.0); double vl=0;
          #pragma omp for
          for(size_t k=0;k<list.size();k++){ const S&s=list[k]; if(s.x<=L) continue; double p=1; for(int u=0;u<6;u++) p*=v[s.q[u]+X]; vl+=2*p; if(p>0) for(int u=0;u<6;u++) gl[s.q[u]+X]+=2*p/v[s.q[u]+X]; }
          #pragma omp critical
          { val+=vl; for(int n=0;n<N;n++) g[n]+=gl[n]; }
        }
        // ratio with the right side of (8.2)
        auto m=[&](double x){double s=0; for(int n=-X;n<=X;n++) if(abs(n)>x) s+=v[n+X]*v[n+X]; return s;};
        double rhs=m(L/2.0)*m(sqrt((double)L)/5)+pow(m(L/8.0),1.5);
        double l1=0; for(auto z:v) l1+=z; 
        if(rhs>0) bestRatio=max(bestRatio,val/rhs);
        if(val>bestT){bestT=val;bv=v;}
        for(int n=-X;n<=X;n++) v[n+X]=0.5*v[n+X]+0.5*g[n+X]/(1.0+n*n)*(3.0/ max(1e-300, sqrt([&]{double s=0; for(int k=-X;k<=X;k++) s+=g[k+X]*g[k+X]/(1.0+k*k); return s;}())));
      }
    }
    printf("L=%4d  sup Theta_L (iteration)=%.4e   L^3 sup=%.3f   max ratio Theta_L/(m_{L/2}m_{sqrtL/5}+m_{L/8}^{3/2})=%.2f\n",L,bestT,bestT*L*(double)L*L,bestRatio);
    // show the support of the maximiser
    vector<pair<double,int>> o; for(int n=-X;n<=X;n++) o.push_back({bv[n+X]*sqrt(1.0+n*n),n}); sort(o.rbegin(),o.rend()); printf("      largest <n>v_n at:"); for(int k=0;k<8;k++) printf(" %d(%.2f)",o[k].second,o[k].first); printf("\n");
  }
}
