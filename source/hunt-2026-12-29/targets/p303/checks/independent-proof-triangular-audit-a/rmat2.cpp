// R(C) for the 3-direction coined walk on Z^2 from boundary values on |z|=1 (auditor's own code).
// stdin: lines with 18 numbers (Re,Im of C row by row) followed by nc and nc critical theta (sorted, in one period 2pi/3)
// stdout: 18 numbers (Re,Im of R row by row)
#include <complex>
#include <vector>
#include <cstdio>
#include <cmath>
#include <algorithm>
using namespace std;
typedef complex<double> cd; typedef long double ld; typedef complex<long double> cl;
static const double PI=acos(-1.0);
struct M3{cd a[3][3];};
static vector<double> gx,gw,hx,hw;
static void gauss(int n,vector<double>&x,vector<double>&w){x.assign(n,0);w.assign(n,0);
  for(int i=0;i<n;i++){ld z=cosl(acosl(-1.0L)*(i+0.75L)/(n+0.5L)),pp=0;
    for(int it=0;it<100;it++){ld p1=1,p2=0;for(int j=0;j<n;j++){ld p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);}
      pp=n*(z*p1-p2)/(z*z-1);ld z1=z;z=z1-p1/pp;if(fabsl(z-z1)<1e-19L)break;}
    x[i]=(double)z;w[i]=(double)(2/((1-z*z)*pp*pp));}}
static M3 inv3(const M3&m){M3 r;auto&a=m.a;cd d=0;
  for(int i=0;i<3;i++)for(int j=0;j<3;j++){int r1=(j+1)%3,r2=(j+2)%3,c1=(i+1)%3,c2=(i+2)%3;r.a[i][j]=a[r1][c1]*a[r2][c2]-a[r1][c2]*a[r2][c1];}
  for(int k=0;k<3;k++)d+=a[0][k]*r.a[k][0];
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.a[i][j]/=d;return r;}
struct Eval{ // integrand in y for fixed z
  cd z,de,C[3][3];cd c[3],b[3];
  // x*adj(1-zDC) = P0+P1 x+P2 x^2, D=diag(1/(xy),x,y)
  inline void acc(cd y,double wt,cd sg,M3&T)const{
    // entries of X=zDC: row0 = z C0j/(xy), row1 = z x C1j, row2 = z y C2j
    cd u0[3],u1[3],u2[3];cd iy=conj(y); // |y|=1
    for(int j=0;j<3;j++){u0[j]=z*C[0][j]*iy;u1[j]=z*C[1][j];u2[j]=z*C[2][j]*y;}
    // matrix 1-X, rows: row0 = e0 - u0/x ; row1 = e1 - x u1 ; row2 = e2-u2
    // adj[i][j] = cofactor(j,i); multiply by x
    cd P[3][3][3]; // power,i,j
    for(int p=0;p<3;p++)for(int i=0;i<3;i++)for(int j=0;j<3;j++)P[p][i][j]=0;
    cd d2[3];for(int j=0;j<3;j++)d2[j]=(j==2?1.0:0.0)-u2[j];
    for(int i=0;i<3;i++){int c1=(i+1)%3,c2=(i+2)%3;
      // j=0: rows 1,2
      {double e1=(c1==1),e2=(c2==1); // (e-xu1) x d2
       cd k0=e1*d2[c2]-e2*d2[c1],k1=-(u1[c1]*d2[c2]-u1[c2]*d2[c1]);P[1][i][0]+=k0;P[2][i][0]+=k1;}
      // j=1: rows 2,0 : d2[c1]*row0[c2]-d2[c2]*row0[c1]
      {double e1=(c1==0),e2=(c2==0);cd k0=d2[c1]*e2-d2[c2]*e1,k1=-(d2[c1]*u0[c2]-d2[c2]*u0[c1]);P[1][i][1]+=k0;P[0][i][1]+=k1;}
      // j=2: rows 0,1 : row0[c1]*row1[c2]-row0[c2]*row1[c1]
      {double a1=(c1==0),a2=(c2==0),b1=(c1==1),b2=(c2==1);
       // (a1-u0[c1]/x)(b2-x u1[c2]) - (a2-u0[c2]/x)(b1-x u1[c1])
       P[1][i][2]+=a1*b2-a2*b1+u0[c1]*u1[c2]-u0[c2]*u1[c1];
       P[2][i][2]+=-a1*u1[c2]+a2*u1[c1];
       P[0][i][2]+=-u0[c1]*b2+u0[c2]*b1;}
    }
    cd z2=z*z,z2d=z2*de;
    cd A=z2d*b[0]*y-z*c[1],G=z2d*b[1]-z*c[0]*iy,B=1.0-z2d*z-z*c[2]*y+z2d*b[2]*iy;
    cd i2G=0.5/G,i2A=0.5/A,isg=1.0/sg;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)
      T.a[i][j]+=wt*(P[0][i][j]*i2G+P[2][i][j]*i2A+(P[1][i][j]-B*(P[0][i][j]*i2G+P[2][i][j]*i2A))*isg);
  }
};
static cd phase_mid(const Eval&E,double kk){ // sigma/|sigma| at y=exp(i kk); D=e^{2iTh}(4|A|^2-bb^2), B=i e^{iTh} bb
  cd z=E.z,de=E.de,y=polar(1.0,kk),iy=conj(y),z2d=z*z*de;
  cd A=z2d*E.b[0]*y-z*E.c[1],G=z2d*E.b[1]-z*E.c[0]*iy,B=1.0-z2d*z-z*E.c[2]*y+z2d*E.b[2]*iy;
  cd eT=sqrt(z*z2d);eT/=abs(eT);double bb=real(B/(cd(0,1)*eT));double om=4*norm(A)-bb*bb;
  if(om<0)return (bb>0?1.0:-1.0)*cd(0,1)*eT; // gap: sigma has the sign of B
  cd sq=eT*sqrt(om),x1=(-B+sq)/(2.0*A);
  cd Az=2.0*z*de*E.b[0]*y-E.c[1],Gz=2.0*z*de*E.b[1]-E.c[0]*iy,Bz=-3.0*z2d-E.c[2]*y+2.0*z*de*E.b[2]*iy;
  return real(-z*(Az*x1*x1+Bz*x1+Gz)/(x1*sq))>0?eT:-eT;}
static int JY=24;
static M3 Mb(double th,const cd Cin[3][3]){
  Eval E;E.z=polar(1.0,th);
  cl U[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++)U[i][j]=cl(Cin[i][j].real(),Cin[i][j].imag());
  for(int it=0;it<3;it++){cl H[3][3],W[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++){cl t=0;for(int k=0;k<3;k++)t+=conj(U[k][i])*U[k][j];H[i][j]=(i==j?cl(3):cl(0))-t;}
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){cl t=0;for(int k=0;k<3;k++)t+=U[i][k]*H[k][j];W[i][j]=t/2.0L;}
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)U[i][j]=W[i][j];}
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)E.C[i][j]=cd((double)U[i][j].real(),(double)U[i][j].imag());
  for(int j=0;j<3;j++){E.c[j]=E.C[j][j];E.b[j]=conj(E.c[j]);}
  cl de=U[0][0]*(U[1][1]*U[2][2]-U[1][2]*U[2][1])-U[0][1]*(U[1][0]*U[2][2]-U[1][2]*U[2][0])+U[0][2]*(U[1][0]*U[2][1]-U[1][1]*U[2][0]);
  E.de=cd((double)de.real(),(double)de.imag());
  cl z=polar(1.0L,(ld)th),c0=U[0][0],c1=U[1][1],c2=U[2][2],b0=conj(c0),b1=conj(c1),b2=conj(c2);
  cl q0=z*z*de*b2,q1=cl(1)-z*z*z*de,q2=-z*c2;cl a1=z*z*de*b0,a0=-z*c1,g1=z*z*de*b1,g0=-z*c0;
  cl p[5]={q0*q0,cl(2)*q0*q1-cl(4)*a0*g0,q1*q1+cl(2)*q0*q2-cl(4)*(a1*g0+a0*g1),cl(2)*q1*q2-cl(4)*a1*g1,q2*q2};
  cl r[4];for(int i=0;i<4;i++)r[i]=polar((ld)(0.9L+0.07L*i),(ld)(0.7L+1.55L*i));
  for(int it=0;it<400;it++){ld ch=0;for(int i=0;i<4;i++){cl f=(((p[4]*r[i]+p[3])*r[i]+p[2])*r[i]+p[1])*r[i]+p[0];cl d=p[4];for(int j=0;j<4;j++)if(j!=i)d*=r[i]-r[j];
      if(abs(d)==0){r[i]+=cl(1e-12L,2e-12L);continue;}cl s=f/d;r[i]-=s;ch=max(ch,abs(s));}if(ch<1e-18L)break;}
  sort(r,r+4,[&](cl a,cl b){ld x=arg(a),y=arg(b);if(x<0)x+=2*acosl(-1.0L);if(y<0)y+=2*acosl(-1.0L);return x<y;});
  double k[5];bool on[5];cd rr[5];for(int i=0;i<4;i++){k[i]=(double)arg(r[i]);if(k[i]<0)k[i]+=2*PI;on[i]=fabsl(abs(r[i])-1)<1e-10L;rr[i]=cd((double)r[i].real(),(double)r[i].imag());}
  k[4]=k[0]+2*PI;on[4]=on[0];rr[4]=rr[0];double lead=(double)norm(c2);
  M3 T;for(int i=0;i<3;i++)for(int j=0;j<3;j++)T.a[i][j]=0;
  for(int i=0;i<4;i++){double lo=k[i],hi=k[i+1],L=hi-lo;if(L<1e-15)continue;cd ph=phase_mid(E,.5*(lo+hi));
    for(int side=0;side<2;side++){int nr=(side?i+1:i)%4;for(int j=0;j<=JY;j++){double ub=pow(2.0,-j-1),ua=(j==JY)?0:ub/2;double m=.5*(ua+ub),h=.5*(ub-ua);
      for(size_t q=0;q<gx.size();q++){double u=m+h*gx[q];double s=sin(PI*u/2);double off=L*s*s;double kk=side?hi-off:lo+off;cd y=polar(1.0,kk);
        double pr=lead;for(int l=0;l<4;l++)pr*=(l==nr&&on[l])?2*sin(off/2):abs(y-rr[l]);
        double jac=L*PI/2*sin(PI*u)*h*gw[q]/(2*PI);E.acc(y,jac,ph*sqrt(pr),T);}}}}
  return T;}
int main(int argc,char**argv){int ny=argc>1?atoi(argv[1]):10,nt=argc>2?atoi(argv[2]):8,JT=argc>3?atoi(argv[3]):36;if(argc>4)JY=atoi(argv[4]);
  gauss(ny,gx,gw);gauss(nt,hx,hw);
  while(true){cd C[3][3];double re,im;for(int i=0;i<3;i++)for(int j=0;j<3;j++){if(scanf("%lf %lf",&re,&im)!=2)return 0;C[i][j]=cd(re,im);}
    int nc;if(scanf("%d",&nc)!=1)return 0;vector<double>t(nc);for(auto&x:t)if(scanf("%lf",&x)!=1)return 0;
    // permutation: channel 0 smallest, channel 1 largest modulus
    int o[3]={0,1,2};sort(o,o+3,[&](int a,int b){return abs(C[a][a])<abs(C[b][b]);});int pi[3]={o[0],o[2],o[1]};cd Cp[3][3];
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)Cp[i][j]=C[pi[i]][pi[j]];
    M3 S;for(int i=0;i<3;i++)for(int j=0;j<3;j++)S.a[i][j]=0;t.push_back(t[0]+2*PI/3);
    for(int i=0;i<nc;i++){double a=t[i],b=t[i+1],h=.5*(b-a);
      for(int side=0;side<2;side++)for(int j=0;j<=JT;j++){double eb=h*pow(2.0,-j),ea=(j==JT)?0:eb/2;double m=.5*(ea+eb),hh=.5*(eb-ea);
        for(size_t q=0;q<hx.size();q++){double e=m+hh*hx[q];double th=side?b-e:a+e;M3 Mi=inv3(Mb(th,Cp));double w=hh*hw[q]*3/(2*PI);
          for(int x=0;x<3;x++)for(int y=0;y<3;y++){cd s=0;for(int k=0;k<3;k++)s+=conj(Mi.a[k][x])*Mi.a[k][y];S.a[x][y]+=w*s;}}}}
    cd Rr[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++)Rr[pi[i]][pi[j]]=S.a[i][j]-(i==j?1.0:0.0);
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)printf("%.15g %.15g ",Rr[i][j].real(),Rr[i][j].imag());printf("\n");fflush(stdout);}
}
