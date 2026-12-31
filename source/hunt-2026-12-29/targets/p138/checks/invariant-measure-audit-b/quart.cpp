#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
int main(){
  double Ms[]={2.5,3,4,6,10,20,40};
  for(double M:Ms){
    printf("M=%4.1f :",M);
    for(int N:{8,16,32,64,128,256,512}){
      std::vector<double> w(2*N+1),W(2*N+1);
      auto a=[](int n){return (double)std::max(1,std::abs(n));};
      for(int n=-N;n<=N;n++){ w[n+N]=std::pow(a(n),-M/2); }
      double S=0,Sno=0;
      #pragma omp parallel for reduction(+:S,Sno) schedule(dynamic,4)
      for(int n1=-N;n1<=N;n1++) for(int n2=-N;n2<=N;n2++) for(int m1=-N;m1<=N;m1++){
        int m2=n1+n2-m1; if(m2<-N||m2>N) continue;
        long D=(long)n1*n1+(long)n2*n2-(long)m1*m1-(long)m2*m2; if(D==0) continue;
        // |Psi| * prod w, computed in a scaled way
        double mx=std::max(std::max(a(n1),a(n2)),std::max(a(m1),a(m2)));
        double L=std::log(mx);
        double psi=std::fabs(std::exp(M*(std::log(a(n1))-L))+std::exp(M*(std::log(a(n2))-L))-std::exp(M*(std::log(a(m1))-L))-std::exp(M*(std::log(a(m2))-L)));
        double lg=M*L-0.5*M*(std::log(a(n1))+std::log(a(n2))+std::log(a(m1))+std::log(a(m2)));
        double t=std::exp(lg);
        S+=psi*t/std::labs(D);
        Sno+=t/std::labs(D);
      }
      printf("  N=%d: %.4f (%.3g)",N,S,Sno); fflush(stdout);
    }
    printf("\n");
  }
}
