// Direct computation (no majorants) for the first step i=-1, f(y)=y (b=1), truncation |n|<=N.
// (1) Hessian in the actions of the averaged sextic term Z6 = k=0 part of (1/2){Q,F}, F = i sum q_k u^(k)/(k.n^2):
//     Z6 = -(1/2) sum_k q_k^2/(k.n^2) * sum_n k_n|k_n| I^{|k|-e_n}
//     Claim used in the twist: |T_ln| <= C*kappa/max(<l>,<n>) for l != n, uniformly in N.
// (2) the first-step variation of E:  V = sum_k |k.w| |q_k|/|k.n^2| |u^(k)|,  w_n = 1/a_n, |u_n| = c_n a_n^{1/2},
//     compared with the same sum without the cancellation (max w instead of |k.w|).
#include <cstdio>
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdlib>
using namespace std;
int main(int argc,char**argv){
  double theta=atof(argv[1]), lam0=atof(argv[2]); int Q0=atoi(argv[3]); // far threshold: k with 4 legs |n|>=Q0 not removed
  printf("theta=%g lambda0=%g far threshold=%d\n",theta,lam0,Q0);
  for(int a4=4;a4<argc;a4++){
    int N=atoi(argv[a4]); int D=2*N+1;
    vector<double> I(D),w(D),u(D),u2(D),lam(D);
    double kap=0;
    for(int j=0;j<D;j++){double n=abs(j-N); double l=lam0+pow(n,theta); if(n==0) l=lam0; lam[j]=l; I[j]=exp(-2*l); w[j]=exp(2*l); u[j]=exp(-l); u2[j]=sqrt(11*l)*exp(-l); kap+=I[j];}
    vector<double> T((size_t)D*D,0.0); // Hessian of Z6
    double V=0,V2=0,Vn=0,Vfar=0,Vnfar=0;
    auto addT=[&](int l,int n,double v){ T[(size_t)l*D+n]+=v; if(l!=n) T[(size_t)n*D+l]+=v; };
    // unordered {a,b}, {c,d}, a<=b, c<=d, a+b=c+d, {a,b} != {c,d}; k and -k both occur
    for(int a=-N;a<=N;a++) for(int b=a;b<=N;b++){ int s=a+b;
      for(int c=max(-N,s-N); 2*c<=s; c++){ int d=s-c; if(d<-N||d>N) continue; if(c==a) continue; // then d==b
        int far=(abs(a)>=Q0)+(abs(b)>=Q0)+(abs(c)>=Q0)+(abs(d)>=Q0); if(far==4) continue;
        double Om=(double)a*a+(double)b*b-(double)c*c-(double)d*d;
        double q=0.5*4.0/((a==b)?2.0:1.0)/((c==d)?2.0:1.0);
        double pref=-0.5*q*q/Om;
        int A=a+N,B=b+N,C=c+N,E=d+N;
        // monomial list: coefficient * I_x I_y I_z ; Hessian contributions
        auto tri=[&](int x,int y,int z,double cf){ double v=pref*cf;
           // d2/dIl dIn of I_x I_y I_z for the multiset {x,y,z}
           if(x!=y&&y!=z&&x!=z){ addT(x,y,v*I[z]); addT(x,z,v*I[y]); addT(y,z,v*I[x]); }
           else if(x==y&&y!=z){ addT(x,x,2*v*I[z]); addT(x,z,2*v*I[x]); }
           else if(x==y&&y==z){ addT(x,x,6*v*I[x]); }
           else abort(); };
        double ka=(a==b)?2:1, kc=(c==d)?2:1;
        // I^{|k|-e_n}
        if(a!=b){ if(c!=d){ tri(C,E,B,1); tri(C,E,A,1);} else { tri(C,C,B,1); tri(C,C,A,1);} }
        else { if(c!=d){ // 4*I_a I_c I_d
                 tri(C,E,A,4);} else {/*impossible*/} }
        if(c!=d){ if(a!=b){ tri(A,B,E,-1); tri(A,B,C,-1);} else { tri(A,A,E,-1); tri(A,A,C,-1);} }
        else { tri(A,B,C,-4); }
        (void)ka;(void)kc;
        double kw=fabs(w[A]+w[B]-w[C]-w[E]); double mw=max(max(w[A],w[B]),max(w[C],w[E]));
        double U=u[A]*u[B]*u[C]*u[E], U2=u2[A]*u2[B]*u2[C]*u2[E];
        double base=q/fabs(Om);
        V+=kw*base*U; V2+=kw*base*U2; Vn+=mw*base*U;
        int mx=max(max(abs(a),abs(b)),max(abs(c),abs(d)));
        if(mx>N/2){ Vfar+=kw*base*U; Vnfar+=mw*base*U; }
      }}
    double off=0, diag=0, plain=0; int ol=0,on=0; 
    for(int l=0;l<D;l++) for(int n=0;n<D;n++){ double t=fabs(T[(size_t)l*D+n])/kap; if(l==n) diag=max(diag,t); else { double m=1+max(abs(l-N),abs(n-N)); if(t*m>off){off=t*m;ol=l-N;on=n-N;} plain=max(plain,t);} }
    // operator norm by power iteration (T symmetric)
    vector<double> x(D),y(D); for(int j=0;j<D;j++) x[j]=1.0/(1+abs(j-N))+0.01*((j*7919)%13);
    double nr=0; for(int it=0;it<60;it++){ double s=0; for(int l=0;l<D;l++){ double r=0; for(int n=0;n<D;n++) r+=T[(size_t)l*D+n]*x[n]; y[l]=r; s+=r*r;} nr=sqrt(s); for(int l=0;l<D;l++) x[l]=y[l]/nr; }
    printf("N=%4d kappa=%.4g | Hessian/kappa: sup diag %.4f, sup offdiag %.4f, sup offdiag*max(<l>,<n>) %.4f at (%d,%d), l2-norm %.4f | E-variation: with cancellation %.5g (typical envelope %.5g), max mode>N/2 part %.3g ; without cancellation %.5g, part>N/2 %.3g\n",
       N,kap,diag,plain,off,ol,on,nr/kap,V*2,V2*2,Vfar*2,Vn*2,Vnfar*2);
    fflush(stdout);
  }
}
