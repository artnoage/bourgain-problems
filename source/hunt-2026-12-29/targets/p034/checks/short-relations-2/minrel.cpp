// shortest relation (coefficients in {-2..2}) in a set A of positive integers, up to length Lmax<=8, meet in the middle.
// stdin: number of sets, then each: size and elements.  Output: per set the minimal length (0 if none up to Lmax).
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cstdlib>
using namespace std;
struct E{int64_t s; int32_t c[4]; int8_t n;}; // up to 4 (index*8+coef+4)
static void gen(const vector<int64_t>&a,int i,int left,int64_t s,E&e,vector<E>&out){
  if(left==0){e.s=s;out.push_back(e);return;}
  if(i==(int)a.size())return;
  gen(a,i+1,left,s,e,out);
  for(int m=-2;m<=2;m++){if(m==0||abs(m)>left)continue; e.c[e.n++]=i*8+m+4; gen(a,i+1,left-abs(m),s+m*a[i],e,out); e.n--;}
}
int main(int argc,char**argv){int Lmax=atoi(argv[1]);int T;if(scanf("%d",&T)!=1)return 1;
 while(T--){int k;if(scanf("%d",&k)!=1)return 1;vector<int64_t>a(k);for(auto&x:a){long long t;if(scanf("%lld",&t)!=1)return 1;x=t;}
  vector<vector<E>> G(5); for(int j=0;j<=(Lmax+1)/2;j++){E e;e.n=0;gen(a,0,j,0,e,G[j]);sort(G[j].begin(),G[j].end(),[](const E&x,const E&y){return x.s<y.s;});}
  int res=0; vector<int> c(k,0);
  for(int L=1;L<=Lmax&&!res;L++){int p=(L+1)/2,q=L/2; auto&U=G[p];auto&V=G[q]; size_t i=0,j=0;
   while(i<U.size()&&j<V.size()&&!res){ if(U[i].s<V[j].s)i++; else if(U[i].s>V[j].s)j++; else{ size_t i2=i,j2=j; while(i2<U.size()&&U[i2].s==U[i].s)i2++; while(j2<V.size()&&V[j2].s==V[j].s)j2++;
     for(size_t x=i;x<i2&&!res;x++)for(size_t y=j;y<j2&&!res;y++){ // m=u-v
        int len=0;bool ok=true; for(int t=0;t<U[x].n;t++)c[U[x].c[t]/8]+=U[x].c[t]%8-4; for(int t=0;t<V[y].n;t++)c[V[y].c[t]/8]-=V[y].c[t]%8-4;
        for(int t=0;t<U[x].n;t++){int id=U[x].c[t]/8; if(abs(c[id])>2)ok=false; len+=abs(c[id]); c[id]=0;}
        for(int t=0;t<V[y].n;t++){int id=V[y].c[t]/8; if(abs(c[id])>2)ok=false; len+=abs(c[id]); c[id]=0;}
        if(ok&&len==L)res=L; }
     i=i2;j=j2; } } }
  printf("%d\n",res);} }
