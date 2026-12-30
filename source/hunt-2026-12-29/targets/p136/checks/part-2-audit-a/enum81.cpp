// Enumeration of all resonant sextuples (n1,n2,n3 | m1,m2,m3) with |.|<=X, disjoint, same sum, same sum of squares.
// Checks Lemma 8.1(i): either |q3|>=x/8 or (|q2|>x/2 and |q4|>0.24 sqrt x).  All tests in exact integer arithmetic.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <omp.h>
using namespace std;
struct T{int q; short a,b,c;};
int main(int argc,char**argv){
  int X=atoi(argv[1]);
  long long total=0,bad=0,caseB=0,caseA=0,both=0, badLen=0;
  double minratio=1e9; int best[6]={0}; int bx=0;
  double minq3=1e9; // min |q3|/x over all
  #pragma omp parallel for schedule(dynamic,4) reduction(+:total,bad,caseB,caseA,both,badLen)
  for(int s=-3*X;s<=3*X;s++){
    vector<T> v;
    for(int a=-X;a<=X;a++){
      for(int b=a;b<=X;b++){
        int c=s-a-b; if(c<b) break; if(c>X) continue;
        T t; t.q=a*a+b*b+c*c; t.a=a;t.b=b;t.c=c; v.push_back(t);
      }
    }
    sort(v.begin(),v.end(),[](const T&x,const T&y){return x.q<y.q;});
    size_t i=0;
    while(i<v.size()){
      size_t j=i; while(j<v.size()&&v[j].q==v[i].q) j++;
      for(size_t p=i;p<j;p++)for(size_t r=p+1;r<j;r++){
        int A[3]={v[p].a,v[p].b,v[p].c},B[3]={v[r].a,v[r].b,v[r].c};
        bool dis=true; for(int u=0;u<3;u++)for(int w=0;w<3;w++) if(A[u]==B[w]) dis=false;
        if(!dis){ // then the claim is that the multisets agree -> impossible for p!=r
          badLen++; continue; }
        int Q[6]={abs(A[0]),abs(A[1]),abs(A[2]),abs(B[0]),abs(B[1]),abs(B[2])};
        sort(Q,Q+6,[](int x,int y){return x>y;});
        long long x=Q[0]; total++;
        bool cA = (8LL*Q[2]>=x);
        bool cB = (2LL*Q[1]>x) && (625LL*Q[3]*Q[3] > 36LL*x); // 0.24=6/25 ; q4>6/25 sqrt x <=> 625 q4^2>36 x
        if(!cA&&!cB) bad++;
        if(cA) caseA++; if(!cA) caseB++; 
        if(!cA){
          double rt=Q[3]/sqrt((double)x);
          #pragma omp critical
          { if(rt<minratio){minratio=rt; for(int u=0;u<3;u++){best[u]=A[u];best[3+u]=B[u];} bx=x;} }
        }
      }
      i=j;
    }
  }
  printf("X=%d sextuples(unordered pairs)=%lld  pairs with a common index but different multisets=%lld  violations=%lld  case |q3|>=x/8: %lld  case |q3|<x/8: %lld  min |q4|/sqrt x in the second case=%.4f at x=%d (%d,%d,%d | %d,%d,%d)\n",X,total,badLen,bad,caseA,caseB,minratio,bx,best[0],best[1],best[2],best[3],best[4],best[5]);
}
