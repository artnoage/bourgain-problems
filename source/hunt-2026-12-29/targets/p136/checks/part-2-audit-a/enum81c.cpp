// Enumeration: in the case |q3|>=x/8 of Lemma 8.1 find min |q4|/|q1| (exact comparison of fractions).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <omp.h>
using namespace std;
struct T{int q; short a,b,c;};
int main(int argc,char**argv){
  int X=atoi(argv[1]);
  long long total=0,viol=0; long long bn=1,bd=1; int best[6]={0};
  #pragma omp parallel for schedule(dynamic,4) reduction(+:total,viol)
  for(int s=-3*X;s<=3*X;s++){
    vector<T> v;
    for(int a=-X;a<=X;a++)for(int b=a;b<=X;b++){int c=s-a-b; if(c<b) break; if(c>X) continue; T t; t.q=a*a+b*b+c*c;t.a=a;t.b=b;t.c=c;v.push_back(t);}
    sort(v.begin(),v.end(),[](const T&x,const T&y){return x.q<y.q;});
    size_t i=0;
    while(i<v.size()){ size_t j=i; while(j<v.size()&&v[j].q==v[i].q) j++;
      for(size_t p=i;p<j;p++)for(size_t r=p+1;r<j;r++){
        int A[3]={v[p].a,v[p].b,v[p].c},B[3]={v[r].a,v[r].b,v[r].c};
        bool dis=true; for(int u=0;u<3;u++)for(int w=0;w<3;w++) if(A[u]==B[w]) dis=false;
        if(!dis) continue;
        int Q[6]={abs(A[0]),abs(A[1]),abs(A[2]),abs(B[0]),abs(B[1]),abs(B[2])};
        sort(Q,Q+6,[](int x,int y){return x>y;});
        if(8LL*Q[2]<Q[0]) continue;
        total++; if(48LL*Q[3]<Q[0]) viol++;
        #pragma omp critical
        { if((long long)Q[3]*bd<bn*(long long)Q[0]){bn=Q[3];bd=Q[0];for(int u=0;u<3;u++){best[u]=A[u];best[3+u]=B[u];}} }
      }
      i=j; }
  }
  printf("X=%d case |q3|>=x/8: %lld sextuples, violations of |q4|>=x/48: %lld, min |q4|/|q1| = %lld/%lld = %.4f at (%d,%d,%d | %d,%d,%d)\n",X,total,viol,bn,bd,(double)bn/bd,best[0],best[1],best[2],best[3],best[4],best[5]);
}
