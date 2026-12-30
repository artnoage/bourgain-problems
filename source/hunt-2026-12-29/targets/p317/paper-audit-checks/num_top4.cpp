// Numerical test of Lemma 4.5:  b/2-(M-m) <= -1 + cl + lambda   and of the disjointness of the sets B(a).
// Outside of a disc D of radius RD in a region G (disc of radius RG, or a random "blob" region), v=|u| e^{-xi.X}.
// polar grid, triangulated (6 neighbours), merge tree with union-find.
#include <bits/stdc++.h>
using namespace std;
typedef double db;
static mt19937_64 rng(12345);
static db U01(){ return uniform_real_distribution<db>(0,1)(rng);} static db N01(){ return normal_distribution<db>(0,1)(rng);}
int main(int argc,char**argv){
  int trials=atoi(argv[1]); if(argc>2) rng.seed(atoi(argv[2]));
  long tot=0,viol=0,eq=0,sumcl=0,sumlam=0,summ=0,sumM=0, skipped=0; long worst=-1000000;
  for(int tr=0;tr<trials;tr++){
    db RD=2+10*U01(), RG=RD+ 1+12*U01();
    int nw=2+(int)(20*U01());
    vector<db> c(nw),th(nw),ph(nw);
    vector<db> kk(nw); db off=(U01()<0.7? 1.0:0.3)*sqrt((db)nw)*2.0*U01(); for(int i=0;i<nw;i++){c[i]=N01();th[i]=2*M_PI*U01();ph[i]=2*M_PI*U01();kk[i]=2.2*U01();}
    // Region: radius function rho(theta) between RD+0.5 and RG
    int nh=6; vector<db> ha(nh),hb(nh); for(int i=0;i<nh;i++){ha[i]=N01()/(i+1);hb[i]=N01()/(i+1);}
    int NT=(int)(RD*90); int NR=(int)((RG-RD)*28)+2; db hr=(RG-RD)/(NR-1);
    vector<db> lu((size_t)NT*NR); vector<signed char> sg((size_t)NT*NR);
    vector<db> gx(NT*(size_t)1),gy(NT);
    #pragma omp parallel for
    for(int i=0;i<NR;i++){ db r=RD+i*hr; for(int j=0;j<NT;j++){ db t=2*M_PI*j/NT; db x=r*cos(t),y=r*sin(t); db u=off,ux=0,uy=0;
        for(int k=0;k<nw;k++){ db a=kk[k]*(cos(th[k])*x+sin(th[k])*y)+ph[k]; u+=c[k]*cos(a); if(i==0){ux-=c[k]*kk[k]*cos(th[k])*sin(a);uy-=c[k]*kk[k]*sin(th[k])*sin(a);} }
        size_t id=(size_t)i*NT+j; lu[id]=log(fabs(u)+1e-300); sg[id]=u>0?1:-1; if(i==0){gx[j]=ux/u;gy[j]=uy/u;} 
        // region mask
        db s=0; for(int q=0;q<nh;q++) s+=ha[q]*cos((q+1)*t)+hb[q]*sin((q+1)*t); db lim=RD+0.6+(RG-RD-0.6)*(0.5+0.5*tanh(s)); if(r>lim) sg[id]=0; }}
    int b=0; for(int j=0;j<NT;j++) if(sg[j]!=sg[(j+1)%NT]) b++;
    // resolution check: every boundary arc must have at least 10 nodes
    { vector<int> z; for(int j=0;j<NT;j++) if(sg[j]!=sg[(j+1)%NT]) z.push_back(j); bool tiny=false; for(size_t q=0;q<z.size();q++){ int g=(z[(q+1)%z.size()]-z[q]+NT)%NT; if(z.size()>1&&g<10) tiny=true;} if(tiny){skipped+=12; continue;} }
    for(int xt=0;xt<12;xt++){
      db q=U01(); db rr=0.35*sqrt((1/(1-q)-1)/2)*U01(); db aa=2*M_PI*U01(); db xi=rr*cos(aa), yi=rr*sin(aa);
      if(rr>6) {skipped++; continue;}
      size_t Nn=(size_t)NT*NR; vector<db> v(Nn);
      for(int i=0;i<NR;i++){ db r=RD+i*hr; for(int j=0;j<NT;j++){ db t=2*M_PI*j/NT; v[(size_t)i*NT+j]=lu[(size_t)i*NT+j]-xi*r*cos(t)-yi*r*sin(t);} }
      vector<int> ord; ord.reserve(Nn); for(size_t k=0;k<Nn;k++) if(sg[k]) ord.push_back(k);
      sort(ord.begin(),ord.end(),[&](int a,int b){return v[a]>v[b];});
      // boundary extrema
      vector<char> typ(NT,0); int M=0,m=0; bool amb=false;
      for(int j=0;j<NT;j++){ int jm=(j+NT-1)%NT,jp=(j+1)%NT; if(sg[jm]!=sg[j]||sg[jp]!=sg[j]) { if((sg[jm]!=sg[j]&&v[j]>v[jp])||(sg[jp]!=sg[j]&&v[j]>v[jm])) amb=true; continue;} db t=2*M_PI*j/NT; db dn=(gx[j]-xi)*cos(t)+(gy[j]-yi)*sin(t);
        if(v[j]>v[jm]&&v[j]>v[jp]){ if(dn<0){M++;typ[j]=1;} if(fabs(dn)<0.06) amb=true;}
        if(v[j]<v[jm]&&v[j]<v[jp]){ if(dn<0){m++;typ[j]=2;} if(fabs(dn)<0.06) amb=true;} }
      if(amb){skipped++;continue;}
      // union find with max over all, max over boundary, list of counted non closing minima inside (flag)
      vector<int> par(Nn,-1); vector<db> mxall(Nn), mxbd(Nn); vector<char> hasmin(Nn,0);
      function<int(int)> F=[&](int x){ while(par[x]!=x){par[x]=par[par[x]];x=par[x];} return x;};
      int cl=0,lam=0,leaves=0; bool bad=false;
      auto nb=[&](int k,int*o){ int i=k/NT,j=k%NT; int n=0; int jm=(j+NT-1)%NT,jp=(j+1)%NT; o[n++]=i*NT+jm;o[n++]=i*NT+jp; if(i+1<NR){o[n++]=(i+1)*NT+j;o[n++]=(i+1)*NT+jp;} if(i>0){o[n++]=(i-1)*NT+j;o[n++]=(i-1)*NT+jm;} return n;};
      map<int,char> dummy;
      for(int k:ord){
        if(k<NT&&typ[k]==2){ // counted minimum: left and right components in {v>v(a)}
          int L=(k+NT-1)%NT,R=(k+1)%NT; if(par[L]<0||par[R]<0){bad=true;break;}
          int fl=F(L),fr=F(R);
          if(fl==fr) cl++;
          else { // non closing: L(a),R(a)
            for(int f:{fl,fr}) if(!hasmin[f]){ leaves++; if(mxbd[f]<mxall[f]) lam++; }
            hasmin[fl]=hasmin[fr]=1; }
        }
        par[k]=k; mxall[k]=v[k]; mxbd[k]=k<NT?v[k]:-1e300; 
        int o[8]; int n=nb(k,o); for(int q=0;q<n;q++){ int w=o[q]; if(par[w]>=0&&sg[w]==sg[k]){ int a=F(w),c2=F(k); if(a!=c2){ par[a]=c2; mxall[c2]=max(mxall[c2],mxall[a]); mxbd[c2]=max(mxbd[c2],mxbd[a]); hasmin[c2]|=hasmin[a]; } } }
      }
      if(bad){skipped++;continue;}
      // main pieces without non closing minima: the piece itself is the leaf
      set<int> roots; for(int j=0;j<NT;j++) roots.insert(F(j));
      int pieces=roots.size();
      for(int f:roots) if(!hasmin[f]){ leaves++; if(mxbd[f]<mxall[f]) lam++; }
      // inequality
      db lhs=b/2.0-(M-m), rhs=-1+cl+lam;
      tot++; if(lhs>rhs+1e-9){viol++; 
        for(int j=0;j<NT;j++){ int jm=(j+NT-1)%NT,jp=(j+1)%NT; if(v[j]>v[jm]&&v[j]>v[jp]&&sg[jm]==sg[j]&&sg[jp]==sg[j]){ db t=2*M_PI*j/NT; db dn=(gx[j]-xi)*cos(t)+(gy[j]-yi)*sin(t); printf("   bd max at j=%d dn=%.4f  v1-v0=%.5f  v2-v1=%.5f sg(1)=%d sg(0)=%d lu=%.3f\n",j,dn,v[NT+j]-v[j],v[2*NT+j]-v[NT+j],sg[NT+j],sg[j],lu[j]); } }
 if(viol<10) printf("VIOLATION b=%d M=%d m=%d cl=%d lam=%d pieces=%d leaves=%d RD=%.2f xi=%.2f\n",b,M,m,cl,lam,pieces,leaves,RD,rr);} 
      if(fabs(lhs-rhs)<1e-9) eq++;
      worst=max(worst,(long)floor(lhs-rhs)); sumcl+=cl;sumlam+=lam;summ+=m;sumM+=M;
      if(pieces<b/2+1) printf("pieces %d < b/2+1, b=%d\n",pieces,b);
    }
  }
  printf("tests %ld violations %ld equality %ld skipped %ld; max(lhs-rhs)=%ld; averages: cl %.2f lambda %.2f m %.2f M %.2f\n",tot,viol,eq,skipped,worst,(db)sumcl/tot,(db)sumlam/tot,(db)summ/tot,(db)sumM/tot);
}
