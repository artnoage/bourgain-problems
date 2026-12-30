// Item (h), cheap version: first degeneration along random geodesics C exp(itH) of U(4), levels only.
// Hit-and-run inside one component U_0 (conservative: also stops when a non-real pair reaches the circle).
// Event = two of the 16 levels merge.  Kinds: fold (g2, g3 -> 0 at the merging level: Kodaira II / cusp),
//   xx = two real levels of the same letter meet with g2 /= 0 (equal levels, or a double eigenvalue with |alpha|<1),
//   pair = p and 1/conj p meet on the circle with g2 /= 0 (wall H, or a double eigenvalue with |alpha|>1),
//   se? = real s,e merge without g2,g3 -> 0 (must not occur).
#include "coin.hpp"
#include <map>
#include <cstring>
struct Ev { std::string kind; double t; double gap, h; int r; std::string info; };
static double gapmin(const std::vector<cq>&z,int&a,int&b){ double m=1e9; for(int i=0;i<16;i++)for(int j=i+1;j<16;j++){ double g=(double)(ab(z[i]-z[j])/(ab(z[i])<1?1:ab(z[i]))); if(g<m){m=g;a=i;b=j;} } return m; }
static M4 at(const M4&C,const M4&H,double t){ return mul(C,expiH(H,t)); }
static double hrel(const Data&d, cd w){ // H(w) relative to its size elsewhere on the circle
    auto H=[&](cd x){ return std::max(std::pow(std::abs(ev(d.g2d,x)),0.25),std::pow(std::abs(ev(d.g3d,x)),1.0/6)); }; double s=0; for(int k=0;k<24;k++) s+=H(std::polar(1.0,2*PI*k/24+0.1)); return H(w)/(s/24); }
static Ev shoot(const M4&C,const M4&H,const std::vector<cq>&z0,double tmax,double gtol){
    std::vector<cq> z=z0; double t=0,dt=tmax/50; int a,b; Ev e; double t_prev=0; std::vector<cq> zp=z; int steps=0;
    while(t<tmax&&steps<3000){ steps++; double g=gapmin(z,a,b); if(g<gtol){ Data d=mkdata(at(C,H,t)); cq za=z[a],zb=z[b]; bool ra=std::fabs((double)(ab(za)-1))<1e-13, rb=std::fabs((double)(ab(zb)-1))<1e-13; cd w=dn((za+zb)/2); double h=hrel(d,w); auto let=[&](cq u){ cd x=dn(u); double th=std::arg(x); return (ev(d.g3d,std::polar(1.0,th))*std::polar(1.0,-6*th)).real()<0?'s':'e'; };
            e.t=t; e.gap=g; e.h=h; Lev L=classify(d,z); e.r=L.th.size(); bool cusp=h<0.25*std::pow(gtol/1e-6,1.0/6)&&h<0.5;
            if(ra&&rb){ char l1=let(za),l2=let(zb); if(l1!=l2) e.kind=cusp?"fold(se)":"se?"; else e.kind=std::string("xx")+l1; }
            else if(!ra&&!rb){ double refl=(double)ab(za*conjq(zb)-mk(1,0)); if(refl<1e-6) e.kind=cusp?"fold(pair)":"pair"; else e.kind="inner"; }
            else e.kind="mixed"; return e; }
        double tn=std::min(t+dt,tmax); Data d=mkdata(at(C,H,tn)); std::vector<cq> y=z; if(t>t_prev) for(int i=0;i<16;i++) y[i]=z[i]+(z[i]-zp[i])*Q((tn-t)/(t-t_prev)); bool ok=roots16(d,y,60); if(ok){ for(int i=0;i<16&&ok;i++){ double m=1e9; for(int j=0;j<16;j++) if(j!=i) m=std::min(m,(double)ab(z[i]-z[j])); if((double)ab(y[i]-z[i])>0.3*m) ok=false; } }
        if(ok){ zp=z; t_prev=t; z=y; t=tn; dt*=1.6; } else { dt/=2; if(dt<1e-15*tmax){ e.kind="stuck"; e.t=t; e.gap=g; e.h=0; e.r=0; return e; } } }
    e.kind=steps>=3000?"steps":"none"; e.t=t; e.gap=0; e.h=0; e.r=0; return e; }
static M4 special(int k){ M4 C=id4(); double s=std::sqrt(0.5); if(k==1){ for(int i=0;i<4;i++)for(int j=0;j<4;j++) C[i][j]=0.5-(i==j); }
    else if(k==2){ double H[2][2]={{s,s},{s,-s}}; for(int i=0;i<4;i++)for(int j=0;j<4;j++) C[i][j]=H[i/2][j/2]*H[i%2][j%2]; }
    else if(k==3){ for(int i=0;i<4;i++)for(int j=0;j<4;j++) C[i][j]=std::polar(0.5,PI/2*i*j); }
    else if(k==4){ C=id4(); }
    else if(k==5){ for(auto&r:C)for(auto&x:r)x=0; C[0][1]=C[1][0]=C[2][3]=C[3][2]=1; }
    else if(k==6){ for(auto&r:C)for(auto&x:r)x=0; C[0][0]=s;C[0][1]=s;C[1][0]=s;C[1][1]=-s;C[2][2]=s;C[2][3]=s;C[3][2]=s;C[3][3]=-s; }
    else if(k==7){ for(auto&r:C)for(auto&x:r)x=0; C[0][2]=s;C[0][3]=s;C[1][2]=s;C[1][3]=-s;C[2][0]=s;C[2][1]=s;C[3][0]=s;C[3][1]=-s; }
    else if(k==8){ for(auto&r:C)for(auto&x:r)x=0; C[0][2]=1;C[2][1]=1;C[1][3]=1;C[3][0]=1; }
    cd f=std::exp(cd(0,-std::arg(det4(C))/4)); for(auto&r:C)for(auto&x:r)x*=f; return C; }
int main(int argc,char**argv){ int seed=atoi(argv[1]),nc=atoi(argv[2]); int sp=argc>3?atoi(argv[3]):0; double eps=argc>4?atof(argv[4]):0; int maxtr=argc>5?atoi(argv[5]):60; std::mt19937_64 rng(seed*1000003ull+sp*7919+17); std::uniform_real_distribution<double> U(0,1);
    std::map<std::string,int> first,all; std::map<std::string,std::pair<double,double>> rat; int onlyprint=argc>6?atoi(argv[6]):-1; std::map<int,std::pair<int,int>> byr; std::map<int,int> hist; int fail=0,done=0,bad=0;
    for(int c=0;c<nc;c++){ M4 C; if(sp==0) C=haarU(rng); else C=mul(special(sp),expiH(gue(rng),eps)); Data d=mkdata(C); std::vector<cq> z; if(!roots16(d,z)){bad++;continue;} Lev L=classify(d,z); if(!L.ok){bad++;continue;} if(c==onlyprint){ printf("START %d",c); for(auto&r:C) for(auto&x:r) printf(" %.17g %.17g",x.real(),x.imag()); puts(""); } int r0=L.th.size(); int tr; bool ok=false; std::string seq;
        for(tr=1;tr<=maxtr;tr++){ M4 H=gue(rng); Ev e=shoot(C,H,z,4.0,1e-7); all[e.kind]++; if(e.gap>0){ double q=e.h/std::pow(e.gap,1.0/6); auto it=rat.find(e.kind); if(it==rat.end()) rat[e.kind]={q,q}; else { it->second.first=std::min(it->second.first,q); it->second.second=std::max(it->second.second,q);} } if(c==onlyprint) printf("EV shot %d kind %s t %.4e gap %.1e h %.3g ratio %.3g r %d\n",tr,e.kind.c_str(),e.t,e.gap,e.h,e.gap>0?e.h/std::pow(e.gap,1.0/6):0.0,e.r); if(tr==1) first[e.kind]++; if(e.kind.substr(0,4)=="fold"){ ok=true; break; } if(e.kind=="se?"||e.kind=="mixed"||e.kind=="stuck"||e.kind=="steps") printf("NOTE seed %d coin %d kind %s t %.3e gap %.1e h %.3g r0 %d\n",seed,c,e.kind.c_str(),e.t,e.gap,e.h,r0);
            double t=e.t*U(rng)*0.98; M4 Cn=at(C,H,t); Data dn_=mkdata(Cn); std::vector<cq> y; if(!roots16(dn_,y)) continue; Lev L2=classify(dn_,y); if(!L2.ok||(int)L2.th.size()!=r0) { printf("NOTE r changed %d -> %d without event\n",r0,(int)L2.th.size()); continue; } C=Cn; z=y; }
        if(c==onlyprint||!ok){ printf("COIN %d",c); for(auto&r:C) for(auto&x:r) printf(" %.17g %.17g",x.real(),x.imag()); puts(""); } done++; byr[r0].second++; if(ok){ byr[r0].first++; hist[tr<=1?1:tr<=2?2:tr<=4?4:tr<=8?8:tr<=16?16:tr<=32?32:64]++; } else { fail++; printf("NOFOLD seed %d coin %d r %d after %d shots\n",seed,c,r0,maxtr); } fflush(stdout); }
    printf("SUM sp %d eps %g seed %d coins %d bad %d nofold %d | by r:",sp,eps,seed,done,bad,fail); for(auto&x:byr) printf(" %d:%d/%d",x.first,x.second.first,x.second.second); printf(" | first shot:"); for(auto&x:first) printf(" %s=%d",x.first.c_str(),x.second); printf(" | all:"); for(auto&x:all) printf(" %s=%d",x.first.c_str(),x.second); printf(" | shots<=:"); for(auto&x:hist) printf(" %d:%d",x.first,x.second); printf(" | ratio:"); for(auto&x:rat) printf(" %s=[%.3g,%.3g]",x.first.c_str(),x.second.first,x.second.second); puts(""); }
