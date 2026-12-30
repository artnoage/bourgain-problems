// Numerical sanity check (no proof): DNLS on a box of Z^3, formula (7) for the frequencies,
// near conservation of the actions (6), no spreading (5).
// i dq/dt = (V + T) q + b |q|^2 q,  4th order splitting, exact linear propagator.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
typedef double D; typedef complex<D> Z;
int n, N;
int id(int a,int b,int e){return (a*n+b)*n+e;}
// Jacobi eigenvalue algorithm for real symmetric matrices
void jacobi(vector<D> A, vector<D>&w, vector<D>&U){
  U.assign(N*N,0); for(int i=0;i<N;i++)U[i*N+i]=1;
  for(int sweep=0;sweep<200;sweep++){
    D off=0; for(int i=0;i<N;i++)for(int j=0;j<i;j++)off+=A[i*N+j]*A[i*N+j];
    if(off<1e-26)break;
    for(int p=0;p<N;p++)for(int q=p+1;q<N;q++){
      D apq=A[p*N+q]; if(fabs(apq)<1e-300)continue;
      D th=(A[q*N+q]-A[p*N+p])/(2*apq), t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)), c=1/sqrt(t*t+1), s=t*c;
      for(int k=0;k<N;k++){D x=A[k*N+p],y=A[k*N+q];A[k*N+p]=c*x-s*y;A[k*N+q]=s*x+c*y;}
      for(int k=0;k<N;k++){D x=A[p*N+k],y=A[q*N+k];A[p*N+k]=c*x-s*y;A[q*N+k]=s*x+c*y;}
      for(int k=0;k<N;k++){D x=U[k*N+p],y=U[k*N+q];U[k*N+p]=c*x-s*y;U[k*N+q]=s*x+c*y;}
    }
  }
  w.resize(N); for(int i=0;i<N;i++)w[i]=A[i*N+i];
}
int main(int argc,char**argv){
  n=argc>1?atoi(argv[1]):5; N=n*n*n; D W=argc>2?atof(argv[2]):200; D A=argc>3?atof(argv[3]):1e-2; D M=argc>4?atof(argv[4]):4;
  int seed=argc>5?atoi(argv[5]):1; int twin=argc>6?atoi(argv[6]):0; D Ttot=argc>7?atof(argv[7]):400; D dt=5e-4;
  mt19937_64 g(seed); uniform_real_distribution<D> un(0,1);
  vector<D> V(N),a(N); for(auto&v:V)v=W*un(g);
  int c=n/2;
  if(twin==1) V[id(c+1,c,c)]=V[id(c,c,c)]+0.01;
  if(twin==2){V[id(c+1,c+1,c)]=V[id(c,c,c)]+0.02; V[id(c,c+1,c)]=V[id(c+1,c,c)]+0.03;}
  vector<D> H(N*N,0);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int e=0;e<n;e++){int r=max(max(1,abs(e-c)),max(abs(i-c),abs(j-c)));int x=id(i,j,e);a[x]=A*pow((D)r,-M);H[x*N+x]=V[x];
    if(i+1<n)H[x*N+id(i+1,j,e)]=H[id(i+1,j,e)*N+x]=1; if(j+1<n)H[x*N+id(i,j+1,e)]=H[id(i,j+1,e)*N+x]=1; if(e+1<n)H[x*N+id(i,j,e+1)]=H[id(i,j,e+1)*N+x]=1;}
  vector<D> E,U; jacobi(H,E,U);
  // labels: greedy assignment by the largest entries
  vector<int> lab(N,-1),used(N,0); {vector<pair<D,pair<int,int>>> L; for(int k=0;k<N;k++)for(int x=0;x<N;x++)L.push_back({-fabs(U[x*N+k]),{k,x}}); sort(L.begin(),L.end());
    for(auto&e:L){int k=e.second.first,x=e.second.second; if(lab[k]<0&&!used[x]){lab[k]=x;used[x]=1;}}}
  vector<Z> q(N); for(int x=0;x<N;x++){D r=sqrt(un(g)),ph=2*M_PI*un(g);q[x]=polar(sqrt(a[x])*r,ph);}
  vector<Z> c0(N); for(int k=0;k<N;k++){Z s=0;for(int x=0;x<N;x++)s+=U[x*N+k]*q[x];c0[k]=s;}
  if(argc>8){int want=atoi(argv[8]);int k0=-1;for(int k=0;k<N;k++)if(lab[k]==want)k0=k;
    printf("label %d: E=%.6f |c0|^2/A=%.3e\n",want,E[k0],norm(c0[k0])/A);
    vector<pair<D,vector<int>>> R;
    for(int p=0;p<N;p++)for(int q2=0;q2<N;q2++)for(int r2=p;r2<N;r2++){ if(q2==p||q2==r2||p==k0||r2==k0)continue; D T4=0;for(int x=0;x<N;x++)T4+=U[x*N+p]*U[x*N+q2]*U[x*N+r2]*U[x*N+k0]; D De=E[p]-E[q2]+E[r2]-E[k0]; D amp=(p==r2?1:2)*fabs(T4)*abs(c0[p])*abs(c0[q2])*abs(c0[r2])/abs(c0[k0])/A; R.push_back({-amp/(fabs(De)+1e-9),{p,q2,r2}});
      if(R.size()>4000000)break;}
    partial_sort(R.begin(),R.begin()+6,R.end());
    for(int i=0;i<6;i++){auto&v=R[i].second;D De=E[v[0]]-E[v[1]]+E[v[2]]-E[k0];printf("  E%d-E%d+E%d-E%d = %.3e   forcing/(A u)=%.3e  ratio*A=%.3e\n",lab[v[0]],lab[v[1]],lab[v[2]],want,De,-R[i].first*(fabs(De)+1e-9),-R[i].first);}
  }
  // Yoshida coefficients
  D w1=1/(2-cbrt(2.0)),w0=-cbrt(2.0)*w1; D cc[4]={w1/2,(w0+w1)/2,(w0+w1)/2,w1/2},dd[3]={w1,w0,w1};
  vector<vector<Z>> P(4,vector<Z>(N*N)); for(int s=0;s<4;s++)for(int x=0;x<N;x++)for(int y=0;y<N;y++){Z z=0;for(int k=0;k<N;k++)z+=U[x*N+k]*U[y*N+k]*polar(1.0,-E[k]*cc[s]*dt);P[s][x*N+y]=z;}
  long steps=(long)(Ttot/dt); int every=5; // sampling dt*every: phases relative to E_k, so no aliasing
  vector<Z> r(N); vector<D> ph(N,0),old(N,0); vector<D> S0(N,0),S1(N,0),S2(N,0),Sy(N,0),Sty(N,0); vector<D> amin(N,1e300),amax(N,0),qmax(N,0);
  for(long st=0;st<=steps;st++){
    if(st%every==0){D t=st*dt; D win=0.5*(1-cos(2*M_PI*st/(D)steps)); win=win*win;
      for(int k=0;k<N;k++){Z s=0;for(int x=0;x<N;x++)s+=U[x*N+k]*q[x]; D m=norm(s);amin[k]=min(amin[k],m);amax[k]=max(amax[k],m);
        D p=arg(s*polar(1.0,E[k]*t)); // slow phase
        if(st==0){ph[k]=p;}else{D dphi=p-old[k];while(dphi>M_PI)dphi-=2*M_PI;while(dphi<-M_PI)dphi+=2*M_PI;ph[k]+=dphi;} old[k]=p;
        S0[k]+=win;S1[k]+=win*t;S2[k]+=win*t*t;Sy[k]+=win*ph[k];Sty[k]+=win*t*ph[k];}
      for(int x=0;x<N;x++)qmax[x]=max(qmax[x],norm(q[x]));}
    if(st==steps)break;
    for(int s=0;s<4;s++){ for(int x=0;x<N;x++){Z z=0;for(int y=0;y<N;y++)z+=P[s][x*N+y]*q[y];r[x]=z;} q=r; if(s<3)for(int x=0;x<N;x++)q[x]*=polar(1.0,-dd[s]*dt*norm(q[x])); }
  }
  printf("n=%d W=%g A=%g M=%g seed=%d twin=%d T=%g\n",n,W,A,M,seed,twin,Ttot);
  D worst=0,worstact=0,worstsup=0; int kw=0;
  vector<D> aj(N); 
  for(int k=0;k<N;k++){
    D slope=(S0[k]*Sty[k]-S1[k]*Sy[k])/(S0[k]*S2[k]-S1[k]*S1[k]); D om=E[k]-slope; // c_k ~ exp(-i om t)
    D pred=E[k]; for(int m=0;m<N;m++){D B=0;for(int x=0;x<N;x++)B+=U[x*N+m]*U[x*N+m]*U[x*N+k]*U[x*N+k];if(m!=k)B*=2;pred+=B*norm(c0[m]);}
    D ak=a[lab[k]]; D err=fabs(om-pred)/pow(ak,9.0/8); if(err>worst){worst=err;kw=k;} D rel=(amax[k]-amin[k])/norm(c0[k]); worstact=max(worstact,rel/pow(ak,0.2));
    if(k<4||err>0.3)printf("  site %d a=%.2e  om-E=%.8e  pred-E=%.8e  diff/a^{9/8}=%.3e  rel.var.act.=%.2e\n",lab[k],ak,om-E[k],pred-E[k],err,rel);
  }
  for(int x=0;x<N;x++)worstsup=max(worstsup,qmax[x]/pow(a[x],0.99));
  printf("  max |om-pred|/a^{9/8} = %.3e;  max rel.var.act./a^{1/5} = %.3e;  max sup_t|q_x|^2/a_x^{0.99} = %.3f\n",worst,worstact,worstsup);
}
