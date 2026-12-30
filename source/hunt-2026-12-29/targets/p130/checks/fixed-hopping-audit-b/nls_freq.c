// Frequencies of the finite DNLS  i q_x' = V_x q_x + q_{x+1}+q_{x-1} + b_x |q_x|^2 q_x  for many initial points in parallel.
// Input (binary, file argv[1]): int n, nrun; double dt; long nsteps; double U0[n*n] (frozen eigenvectors, U0[x*n+j]); double lam0[n];
//   then for every run: double E[n], Psi[n*n] (eigen-decomposition of V0+h, Psi[x*n+k]), b[n], q0[2n].
// Output (argv[2]): for every run: omega[n] (weighted Birkhoff average of d/dt(-arg u_j)), min/max of |u_j|^2/|u_j(0)|^2.
// Integrator: Laskar-Robutel SABA_5 (Gauss-Legendre nodes): error eps*dt^10 + eps^2*dt^2.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
#include <omp.h>
typedef double complex cd;
static const double gx[5]={-0.9061798459386639927976,-0.5384693101056830910363,0.0,0.5384693101056830910363,0.9061798459386639927976};
static const double gw[5]={0.2369268850561890875143,0.4786286704993664680413,0.5688888888888888888889,0.4786286704993664680413,0.2369268850561890875143};
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); int n,nr; double dt; long ns;
  if(fread(&n,4,1,f)!=1||fread(&nr,4,1,f)!=1||fread(&dt,8,1,f)!=1||fread(&ns,8,1,f)!=1) return 1;
  double*U0=malloc(8*n*n),*lam=malloc(8*n);
  if(fread(U0,8,n*n,f)!=(size_t)(n*n)||fread(lam,8,n,f)!=(size_t)n) return 1;
  size_t sz=n+n*n+n+2*n; double*D=malloc(8*sz*nr);
  if(fread(D,8,sz*nr,f)!=sz*nr) return 1; fclose(f);
  double*out=malloc(8*3*n*nr);
  double W=0; for(long s=0;s<ns;s++){double t=(s+0.5)/ns; W+=exp(-1.0/(t*(1-t)));}
  double c[6]; c[0]=(1+gx[0])/2; for(int i=1;i<5;i++) c[i]=(gx[i]-gx[i-1])/2; c[5]=c[0];
  #pragma omp parallel for schedule(dynamic)
  for(int r=0;r<nr;r++){
    double*E=D+r*sz,*P=E+n,*b=P+n*n,*q0=b+n;
    cd q[64],k[64],u[64]; double ph[64],pho[64],av[64],u20[64],mn[64],mx[64];
    cd M[6][64*64/1]; // propagators exp(-i c dt H) as full matrices (first stage merged)
    static __thread cd MM[6][64*64];
    for(int i=0;i<6;i++) for(int x=0;x<n;x++) for(int y=0;y<n;y++){ cd z=0; for(int m=0;m<n;m++) z+=P[x*n+m]*P[y*n+m]*cexp(-I*c[i]*dt*E[m]); MM[i][x*n+y]=z; }
    for(int x=0;x<n;x++) q[x]=q0[2*x]+I*q0[2*x+1];
    for(int j=0;j<n;j++){ u[j]=0; for(int x=0;x<n;x++) u[j]+=U0[x*n+j]*q[x]; pho[j]=-carg(u[j]); u20[j]=creal(u[j]*conj(u[j])); mn[j]=mx[j]=1; av[j]=0; }
    for(long s=0;s<ns;s++){
      for(int i=0;i<6;i++){
        for(int x=0;x<n;x++){ cd z=0; cd*mm=MM[i]+x*n; for(int y=0;y<n;y++) z+=mm[y]*q[y]; k[x]=z; }
        if(i<5) for(int x=0;x<n;x++){ double a2=creal(k[x])*creal(k[x])+cimag(k[x])*cimag(k[x]); q[x]=k[x]*cexp(-I*b[x]*a2*gw[i]/2*dt); }
        else memcpy(q,k,sizeof(cd)*n);
      }
      double t=(s+0.5)/ns, w=exp(-1.0/(t*(1-t)))/W;
      for(int j=0;j<n;j++){ cd z=0; for(int x=0;x<n;x++) z+=U0[x*n+j]*q[x];
        double p=-carg(z), d=p-pho[j]-lam[j]*dt; d-=2*M_PI*rint(d/(2*M_PI)); av[j]+=w*d; pho[j]=p;
        double a=(creal(z)*creal(z)+cimag(z)*cimag(z))/u20[j]; if(a<mn[j])mn[j]=a; if(a>mx[j])mx[j]=a; }
    }
    for(int j=0;j<n;j++){ out[3*n*r+j]=av[j]/dt; out[3*n*r+n+j]=mn[j]; out[3*n*r+2*n+j]=mx[j]; }
  }
  f=fopen(argv[2],"wb"); fwrite(out,8,3*n*nr,f); fclose(f); return 0;
}
