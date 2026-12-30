// Item (f), E2: coins near W_D.  C_b = P_E + V on E^perp (double eigenvalue 1 at k = 0, z = 1).  Q_E(xi) = det(xi1 V1|E + xi2 V2|E):
// negative definite <=> |alpha| < 1, indefinite <=> |alpha| > 1.  Perturb by exp(i eps H) and look at the two levels near w = 1.
#include "coin.hpp"
#include <map>
int main(int argc,char**argv){ int seed=atoi(argv[1]),n=atoi(argv[2]); std::mt19937_64 rng(seed*7777ull+3); std::normal_distribution<double> N; std::map<std::string,int> cnt; double worst=0,wr=0; int nr=0;
    for(int c=0;c<n;c++){ M4 U=haarU(rng); // columns 0,1 span E, 2,3 span E^perp
        M4 W=haarU(rng); double a=PI*(0.2+1.6*std::generate_canonical<double,53>(rng)),b=PI*(0.2+1.6*std::generate_canonical<double,53>(rng)); // V = u diag(e^{ia},e^{ib}) u^*  with a random u in U(2)
        cd u[2][2]={{W[0][0],W[0][1]},{W[1][0],W[1][1]}}; double nn=std::sqrt(std::norm(u[0][0])+std::norm(u[1][0])); u[0][0]/=nn;u[1][0]/=nn; u[0][1]=-std::conj(u[1][0]);u[1][1]=std::conj(u[0][0]); cd V[2][2]; cd ph[2]={std::polar(1.0,a),std::polar(1.0,b)}; for(int i=0;i<2;i++)for(int j=0;j<2;j++){V[i][j]=0;for(int k=0;k<2;k++)V[i][j]+=u[i][k]*ph[k]*std::conj(u[j][k]);}
        M4 C; for(int i=0;i<4;i++)for(int j=0;j<4;j++){ cd s=U[i][0]*std::conj(U[j][0])+U[i][1]*std::conj(U[j][1]); for(int k=0;k<2;k++)for(int l=0;l<2;l++) s+=U[i][2+k]*V[k][l]*std::conj(U[j][2+l]); C[i][j]=s; }
        // Q_E as a binary quadratic form
        auto rest=[&](int j,cd m[2][2]){ double d[4]={0,0,0,0}; if(j==0){d[0]=1;d[1]=-1;} else {d[2]=1;d[3]=-1;} for(int x=0;x<2;x++)for(int y=0;y<2;y++){m[x][y]=0;for(int i=0;i<4;i++)m[x][y]+=std::conj(U[i][x])*d[i]*U[i][y];} }; cd A[2][2],B[2][2]; rest(0,A);rest(1,B);
        double qa=(A[0][0]*A[1][1]-A[0][1]*A[1][0]).real(),qc=(B[0][0]*B[1][1]-B[0][1]*B[1][0]).real(),qb=(A[0][0]*B[1][1]+B[0][0]*A[1][1]-A[0][1]*B[1][0]-B[0][1]*A[1][0]).real(); double disc=qb*qb-4*qa*qc; bool big=disc>0; if(std::fabs(disc)<0.02) { cnt["skipped (Q_E nearly degenerate)"]++; c--; continue; }
        cd dd=det4(C); double al=std::arg(dd)/4; M4 C1=C; for(auto&r:C1)for(auto&x:r)x*=std::polar(1.0,-al); // det = 1; the level moves to w_0 = e^{2 i al}
        cd w0=std::polar(1.0,2*al); M4 H=gue(rng); double prev=-1; for(double eps:{1e-4,1e-6}){ M4 Ce=mul(C1,expiH(H,eps)); Data d=mkdata(Ce); std::vector<cq> z; if(!roots16(d,z)){cnt["rootfail"]++;break;} Lev L=classify(d,z); std::vector<std::pair<double,int>> o; for(int i=0;i<16;i++) o.push_back({std::abs(dn(z[i])-w0),i}); std::sort(o.begin(),o.end()); cq x=z[o[0].second],y=z[o[1].second]; auto cl=[&](cq u){ if(std::fabs((double)(ab(u)-1))>1e-13) return '-'; double th=std::arg(dn(u)); return (ev(d.g3d,std::polar(1.0,th))*std::polar(1.0,-6*th)).real()<0?'s':'e'; }; std::string k=std::string(big?"|alpha|>1":"|alpha|<1")+" -> "+cl(x)+cl(y);
            double third=o[2].first; if(third<0.02){ if(eps==1e-4) cnt["other level too close"]++; break; }
            if(eps==1e-6){ // consistency: distance of the two levels scales with eps
                double g=o[1].first; if(prev>0) worst=std::max(worst,std::fabs(prev/g/100-1)); Per P=periods(d,L); if(P.ok){ if(big){ // phase containing w0
                        int nl=L.th.size(); double t0=std::fmod(std::arg(w0)+2*PI,2*PI); int ph=nl-1; for(int i=0;i<nl;i++) if(L.th[i]<t0) ph=i; char ty=P.word[2*ph+1]; k+=std::string(" phase ")+ty; int ip=0; double bd=1e9; for(size_t i=0;i<P.in.size();i++) if(std::abs(P.in[i]-w0)<bd){bd=std::abs(P.in[i]-w0);ip=i;} double R=1e9; if(ty=='N') R=std::min(P.RN[1][ip],P.RN[2][ip])/P.nm; if(ty=='G') R=std::min(P.RG[1][ip],P.RG[2][ip])/P.np; wr=std::max(wr,R); nr++; }
                    else { // the class over the short arc between the two letters
                        double v=1e9; for(int q=1;q<=2;q++){ v=std::min(v,P.bG[q]/P.np); if(P.aG[q]) v=std::min(v,P.aGv[q]/P.np); if(P.cG[q]) v=std::min(v,P.cGv[q]/P.np); } wr=std::max(wr,v); nr++; } } else k+=" (periods not ok)"; cnt[k]++; }
            prev=o[1].first; } }
    printf("seed %d:\n",seed); for(auto&x:cnt) printf("  %-40s %d\n",x.first.c_str(),x.second); printf("  scaling of the distance of the levels with eps, worst relative deviation %.2e\n  largest value of the vanishing pairing at eps=1e-6 (normalised by n): %.2e (%d coins)\n",worst,wr,nr); }
