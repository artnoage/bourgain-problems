// Second enumeration for Lemma 8.1(i): the case |q3|<x/8, arbitrary large x: run over all (q_a,q_b | q_c,q_d) with |.|<=b,
// solve for the two large indices of opposite sign:  p-q=alpha, p^2-q^2=beta.   (Large indices with the same sign are impossible: checked in enum81.)
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <cmath>
#include <omp.h>
using namespace std;
int main(int argc,char**argv){
  int b=atoi(argv[1]); long long tot=0,bad=0,badhalf=0; double mn=1e9,mnb=1e9; long long maxx=0; int best[4]={0}; long long bx=0;
  double minal=1e9;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:tot,bad,badhalf)
  for(int qa=-b;qa<=b;qa++)for(int qb=qa;qb<=b;qb++)for(int qc=-b;qc<=b;qc++)for(int qd=qc;qd<=b;qd++){
    if(qa==qc||qa==qd||qb==qc||qb==qd) continue;
    // (p,qa,qb | q,qc,qd):  p+qa+qb=q+qc+qd ; squares
    long long al=qc+qd-qa-qb, be=(long long)qc*qc+(long long)qd*qd-(long long)qa*qa-(long long)qb*qb;
    if(al==0) continue; if(be%al) continue; long long su=be/al; if((su+al)%2) continue;
    long long p=(su+al)/2,q=(su-al)/2;
    if(p==qc||p==qd||q==qa||q==qb) continue;
    long long Q[4]={abs(qa),abs(qb),abs(qc),abs(qd)}; sort(Q,Q+4,[](long long x,long long y){return x>y;});
    long long x=max(llabs(p),llabs(q)), y=min(llabs(p),llabs(q));
    if(y<Q[0]) continue; // want p,q the two largest
    if(8*Q[0]>=x) continue;
    tot++;
    if(!(2*y>x)) badhalf++;
    if(!(625*Q[1]*Q[1]>36*x)) bad++;
    double r=Q[1]/sqrt((double)x), rb=Q[0]/sqrt((double)x);
    #pragma omp critical
    { if(r<mn){mn=r;best[0]=qa;best[1]=qb;best[2]=qc;best[3]=qd;bx=x;} if(rb<mnb) mnb=rb; if(x>maxx) maxx=x;}
  }
  printf("b=%d: sextuples in the case |q3|<x/8: %lld, violations |q2|>x/2: %lld, violations |q4|>0.24 sqrt x: %lld, min |q4|/sqrt x=%.4f (x=%lld; %d,%d|%d,%d), min |q3|/sqrt x=%.4f (proved: >0.866), max x=%lld\n",b,tot,badhalf,bad,mn,bx,best[0],best[1],best[2],best[3],mnb,maxx);
}
