// Lemma 3.2, degree eight, dimension d=1,2,3 under (DC): S=0 exactly. Random small q3..q8 (3 plus, 3 minus), solve for q1.
// Also (A1),(A2)-tori coming from the multiplication of a field: Z[theta], theta^d = 2 ... resonance <=> sum s q =0, sum s q^2 =0 in Z[theta].
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <random>
#include <array>
using namespace std;
typedef long long ll; typedef __int128 LL;
int d; int mode;
typedef array<ll,3> V;
static ll n2(const V&a){ll r=0;for(int i=0;i<d;i++)r+=a[i]*a[i];return r;}
// multiplication in Z[theta], theta^d=2 (d=2: sqrt2; d=3: cube root 2)
static V mul(const V&a,const V&b){V r={0,0,0};for(int i=0;i<d;i++)for(int j=0;j<d;j++){int k=i+j;ll c=a[i]*b[j];if(k>=d){k-=d;c*=2;}r[k]+=c;}return r;}
bool solve(const V q[6],const int s[6],V&q1,V&q2){
  V a={0,0,0};for(int i=0;i<6;i++)for(int k=0;k<d;k++)a[k]-=s[i]*q[i][k];
  bool z=true;for(int k=0;k<d;k++)if(a[k])z=false; if(z)return false;
  if(mode==0){
    ll M[3][3];for(int i=0;i<d;i++)for(int j=0;j<d;j++){M[i][j]=a[i]*a[j];for(int l=0;l<6;l++)M[i][j]-=s[l]*q[l][i]*q[l][j];}
    int p=-1;for(int k=0;k<d;k++)if(a[k]){p=k;break;}
    if(M[p][p]%(2*a[p]))return false; q1={0,0,0};q1[p]=M[p][p]/(2*a[p]);
    for(int j=0;j<d;j++)if(j!=p){ll r=M[p][j]-q1[p]*a[j];if(r%a[p])return false;q1[j]=r/a[p];}
    for(int i=0;i<d;i++)for(int j=0;j<d;j++)if(q1[i]*a[j]+a[i]*q1[j]!=M[i][j])return false;
  } else {
    // 2 a*q1 = a^2 - sum s q^2 in Z[theta]
    V R=mul(a,a);for(int l=0;l<6;l++){V t=mul(q[l],q[l]);for(int k=0;k<d;k++)R[k]-=s[l]*t[k];}
    // matrix of multiplication by 2a
    double A[3][4];LL Ai[3][4];
    for(int j=0;j<d;j++){V e={0,0,0};e[j]=1;V c=mul(a,e);for(int i=0;i<d;i++)Ai[i][j]=2*c[i];}
    for(int i=0;i<d;i++)Ai[i][d]=R[i];
    // Cramer
    auto det=[&](int col)->LL{LL B[3][3];for(int i=0;i<d;i++)for(int j=0;j<d;j++)B[i][j]=(j==col)?Ai[i][d]:Ai[i][j];
      if(d==1)return B[0][0]; if(d==2)return B[0][0]*B[1][1]-B[0][1]*B[1][0];
      return B[0][0]*(B[1][1]*B[2][2]-B[1][2]*B[2][1])-B[0][1]*(B[1][0]*B[2][2]-B[1][2]*B[2][0])+B[0][2]*(B[1][0]*B[2][1]-B[1][1]*B[2][0]);};
    LL D=det(-1); if(D==0){printf("det 0\n");exit(1);}
    q1={0,0,0};for(int j=0;j<d;j++){LL n=det(j);if(n%D)return false;q1[j]=(ll)(n/D);}
  }
  q2={0,0,0};for(int k=0;k<d;k++)q2[k]=q1[k]-a[k];
  return true;
}
int main(int argc,char**argv){
  d=atoi(argv[1]);mode=atoi(argv[2]);int b=atoi(argv[3]);ll N=atoll(argv[4]);
  double mu1=mode==0?2:d+1, mu2=mode==0?1:max((d+1)/2.0,d-1.0);
  mt19937_64 rng(12345+b+100*d+mode); 
  int s[6]={1,1,1,-1,-1,-1};
  double m1=0,m2=0,m3=0,m4=9; ll cnt=0,bad=0; V W[8];
  for(ll it=0;it<N;it++){
    int bb0=1+rng()%b; int yy0=1+rng()%bb0; uniform_int_distribution<int> U(-bb0,bb0),Y(-yy0,yy0);
    V q[6]; int big=rng()%6; for(int i=0;i<6;i++){q[i]={0,0,0};for(int k=0;k<d;k++)q[i][k]=(i==big)?U(rng):Y(rng);}
    V q1,q2; if(!solve(q,s,q1,q2))continue;
    // cancel test: no common index with both signs
    V P[4]={q1,q[0],q[1],q[2]},M[4]={q2,q[3],q[4],q[5]}; bool c=false;for(auto&u:P)for(auto&v:M)if(u==v)c=true; if(c)continue;
    array<ll,8> L;for(int i=0;i<4;i++){L[i]=n2(P[i]);L[4+i]=n2(M[i]);} sort(L.begin(),L.end(),greater<ll>());
    cnt++; if(L[3]==0){bad++;continue;}
    double x=sqrt((double)L[0]),x2=sqrt((double)L[1]),B=sqrt((double)L[2]),y=sqrt((double)L[3]);
    m1=max(m1,x/pow(B,mu1)); double r=x/pow(B*y,mu2); if(r>m2){m2=r;for(int i=0;i<4;i++){W[i]=P[i];W[4+i]=M[i];}} m3=max(m3,x/(pow(B,d-1)*y*y+B)); m4=min(m4,x2/x);
  }
  printf("d=%d mode=%d b<=%d: resonances %lld, q4=0: %lld; max x/b^mu1 = %.3f; max x/(by)^mu2 = %.3f; max x/(b^(d-1)y^2+b)=%.3f; min q2/q1=%.3f\n",d,mode,b,cnt,bad,m1,m2,m3,m4);
  printf("   n:");for(int i=0;i<4;i++){printf("(");for(int k=0;k<d;k++)printf("%lld%s",W[i][k],k<d-1?",":")");}printf(" m:");for(int i=4;i<8;i++){printf("(");for(int k=0;k<d;k++)printf("%lld%s",W[i][k],k<d-1?",":")");}printf("\n");
}
