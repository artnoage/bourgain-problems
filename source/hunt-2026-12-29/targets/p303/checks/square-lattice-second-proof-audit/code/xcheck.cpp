// prints the pairings of coins read from stdin (32 doubles per coin), for a comparison with pairings.py
#include "coin.hpp"
#include <iostream>
#include <chrono>
int main(){ M4 C; while(true){ for(int i=0;i<4;i++)for(int j=0;j<4;j++){ double a,b; if(!(std::cin>>a>>b)) return 0; C[i][j]=cd(a,b);} auto t0=std::chrono::steady_clock::now(); Data d=mkdata(C); std::vector<cq> z; bool ok=roots16(d,z); Lev L=classify(d,z); auto t1=std::chrono::steady_clock::now(); Per P=periods(d,L); auto t2=std::chrono::steady_clock::now();
        printf("%d %d %s %.3e", (int)(ok&&L.ok&&P.ok), P.r, P.word.c_str(), P.maxerr); for(int k=1;k<=2;k++) printf(" %.15g %.15g %.15g %.15g",P.hN[k],P.bN[k],P.aNv[k],P.cNv[k]); for(int k=1;k<=2;k++) printf(" %.15g %.15g %.15g %.15g",P.hG[k],P.bG[k],P.aGv[k],P.cGv[k]);
        double nm=P.hN[1]+P.hN[2],np=P.hG[1]+P.hG[2]; auto V=[&](std::array<double,6>&p,double n){ double s=2*p[0]*p[0]; for(int i=1;i<5;i++) s+=p[i]*p[i]/2; return n*n*(2*p[5]+2-s); }; printf(" V %.15g %.15g ms %.2f %.2f\n",V(P.pm,nm),V(P.pp,np),std::chrono::duration<double,std::milli>(t1-t0).count(),std::chrono::duration<double,std::milli>(t2-t1).count()); fflush(stdout);} }
