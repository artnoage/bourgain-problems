/* High precision evaluation of M(s;C) = int (1 - e^{is} D(k) C)^{-1} dk and of int N^*N ds.   (auditor's own program)
 *
 * k_1-integral by residues: with p(w1,w2) = det(1-zD C) = al w1 + be + ga/w1 and adj = A1 w1 + A0 + A_{-1}/w1,
 *   (1/2 pi) int dk_1 (...) = [ A0 - 2 (ga A1 + al A_{-1})/(be + R) ] / R,  R = sqrt(be^2-4 al ga), |be+R| > |be-R|  (Im s > 0).
 * k_2-integral on the real axis by Gauss-Legendre on graded panels, real branch points (s real) removed by k = a +- u^2.
 * For real s everything is the boundary value from Im s > 0.  NOTHING from the audited text (no Puiseux expansion etc.) is used.
 *
 * usage: walkM < input
 * input: prec nk
 *        16 complex entries of C (re im as decimal strings), row by row
 *        command lines:  M re(s) im(s)            -> prints M(s)
 *                        I njobs ...               -> integral of N^*N ds over a list of pieces, see below
 *        pieces:  L c d n         linear panel [c,d], n nodes
 *                 E s0 len h      tanh-sinh piece  int_0^{|len|} f(s0 + sign(len)*sigma) d sigma, singular at s0 , step h
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#include <flint/flint.h>
#include <flint/arb.h>
#include <flint/acb.h>
#include <flint/acb_mat.h>
#include <flint/acb_poly.h>
#include <flint/arb_hypgeom.h>

#define RHOMIN 3.3
static slong prec;
static int NK;
static arb_ptr GX, GW;            /* Gauss nodes on [-1,1] for the k-integral */

static acb_mat_t Acoef[3][3][4];
static acb_t pcoef[3][3][5];
static acb_t sqdet;

static void gauss(arb_ptr x, arb_ptr w, int n) {
  for (int k = 0; k < n; k++) arb_hypgeom_legendre_p_ui_root(x+k, w+k, n, k, prec);
}
static void setup_coin(const acb_mat_t C) {
  acb_t d, t; acb_init(d); acb_init(t);
  for (int i=0;i<3;i++) for (int j=0;j<3;j++) { for (int k=0;k<4;k++) { acb_mat_init(Acoef[i][j][k],4,4); acb_mat_zero(Acoef[i][j][k]); }
    for (int k=0;k<5;k++) { acb_init(pcoef[i][j][k]); acb_zero(pcoef[i][j][k]); } }
  for (int S=0;S<16;S++) {
    int idx[4], n=0; for (int m=0;m<4;m++) if (S>>m&1) idx[n++]=m;
    int i=((S>>0)&1)-((S>>1)&1)+1, j=((S>>2)&1)-((S>>3)&1)+1;
    if (n==0) acb_one(d); else { acb_mat_t B; acb_mat_init(B,n,n);
      for (int r=0;r<n;r++) for (int c=0;c<n;c++) acb_set(acb_mat_entry(B,r,c),acb_mat_entry(C,idx[r],idx[c]));
      acb_mat_det(d,B,prec); acb_mat_clear(B); }
    if (n&1) acb_neg(d,d);
    acb_add(pcoef[i][j][n],pcoef[i][j][n],d,prec);
  }
  /* adj_{rc} = (-1)^{r+c} det( rows != c , columns != r ) */
  for (int r=0;r<4;r++) for (int c=0;c<4;c++) {
    int R[3],Q[3],a=0,b=0; for (int m=0;m<4;m++) { if (m!=c) R[a++]=m; if (m!=r) Q[b++]=m; }
    for (int S=0;S<8;S++) {
      acb_mat_t B; acb_mat_init(B,3,3); int n=0,i=1,j=1;
      for (int m=0;m<3;m++) { int row=R[m];
        if (S>>m&1) { n++; if (row==0) i++; if (row==1) i--; if (row==2) j++; if (row==3) j--;
          for (int l=0;l<3;l++) acb_neg(acb_mat_entry(B,m,l),acb_mat_entry(C,row,Q[l])); }
        else for (int l=0;l<3;l++) acb_set_si(acb_mat_entry(B,m,l), row==Q[l]); }
      acb_mat_det(d,B,prec); if ((r+c)&1) acb_neg(d,d);
      acb_add(acb_mat_entry(Acoef[i][j][n],r,c),acb_mat_entry(Acoef[i][j][n],r,c),d,prec);
      acb_mat_clear(B); }
  }
  acb_init(sqdet); acb_mat_det(d,C,prec); acb_sqrt(sqdet,d,prec);
  acb_clear(d); acb_clear(t);
}

static double rho_of(double complex z) { /* Bernstein parameter w.r.t. [-1,1] */
  double complex q = csqrt(z*z-1); double r=cabs(z+q), r2=cabs(z-q); return r>r2?r:r2; }

/* scalar accumulators */
typedef struct { acb_t J[3]; acb_t L[5]; } acc_t;

typedef struct {
  acb_t al[3], be[3], ga[3];      /* hatted coefficients, index j+1 */
  acb_t rk[4];                    /* roots in k-plane */
  acb_t CC;                       /* Delta = CC prod sin((k-kj)/2) */
  int isreal;                     /* s real */
} loc_t;

static void lin3(acb_t r, acb_t c[3], const acb_t w, const acb_t wi) {
  acb_mul(r,c[2],w,prec); acb_addmul(r,c[0],wi,prec); acb_add(r,r,c[1],prec); }

/* add one node: k given through differences dk[j]=k-kj ; weight wt (real) ; mode: 0 complex s; 1 real s, Delta>0 ; 2 real s, Delta<0 with sign sg */
static void add_node(acc_t *ac, loc_t *lo, const arb_t k, acb_t dk[4], const arb_t wt, int mode, int sg) {
  static int init=0; static acb_t w,wi,be,D,R,t,u,pw,sum; static arb_t x;
  if (!init) { acb_init(w);acb_init(wi);acb_init(be);acb_init(D);acb_init(R);acb_init(t);acb_init(u);acb_init(pw);acb_init(sum);arb_init(x);init=1; }
  arb_sin_cos(acb_imagref(w),acb_realref(w),k,prec); acb_conj(wi,w);
  lin3(be,lo->be,w,wi);
  acb_set(D,lo->CC);
  for (int j=0;j<4;j++) { acb_mul_2exp_si(t,dk[j],-1); acb_sin(t,t,prec); acb_mul(D,D,t,prec); }
  if (mode==0) { acb_sqrt(R,D,prec); acb_add(t,be,R,prec); acb_sub(u,be,R,prec);
    arb_t a,b; arb_init(a);arb_init(b); acb_abs(a,t,53); acb_abs(b,u,53);
    if (arf_cmp(arb_midref(a),arb_midref(b))<0) acb_neg(R,R); arb_clear(a);arb_clear(b); }
  else { arb_zero(acb_imagref(be)); arb_abs(x,acb_realref(D)); arb_sqrt(x,x,prec); acb_zero(R);
    if (mode==1) { if (arf_sgn(arb_midref(acb_realref(be)))<0) arb_neg(x,x); arb_set(acb_realref(R),x); }
    else { if (sg<0) arb_neg(x,x); arb_set(acb_imagref(R),x); } }
  acb_inv(t,R,prec); acb_mul_arb(t,t,wt,prec);         /* wt/R */
  acb_add(ac->J[1],ac->J[1],t,prec); acb_addmul(ac->J[2],t,w,prec); acb_addmul(ac->J[0],t,wi,prec);
  acb_add(sum,be,R,prec); acb_div(t,t,sum,prec);       /* wt/(R(be+R)) */
  acb_add(ac->L[2],ac->L[2],t,prec);
  acb_mul(u,t,w,prec); acb_add(ac->L[3],ac->L[3],u,prec); acb_addmul(ac->L[4],u,w,prec);
  acb_mul(u,t,wi,prec); acb_add(ac->L[1],ac->L[1],u,prec); acb_addmul(ac->L[0],u,wi,prec);
}

static long NODES=0;
/* determine sign mode at a real point k (real s): returns mode, sg */
static void mode_at(loc_t *lo, loc_t *lods, const arb_t k, int *mode, int *sg) {
  acb_t w,wi,al,be,ga,D,t; acb_init(w);acb_init(wi);acb_init(al);acb_init(be);acb_init(ga);acb_init(D);acb_init(t);
  arb_sin_cos(acb_imagref(w),acb_realref(w),k,prec); acb_conj(wi,w);
  acb_set(D,lo->CC); for (int j=0;j<4;j++) { acb_sub_arb(t,lo->rk[j],k,prec); acb_neg(t,t); acb_mul_2exp_si(t,t,-1); acb_sin(t,t,prec); acb_mul(D,D,t,prec); }
  if (arf_sgn(arb_midref(acb_realref(D)))>0) { *mode=1; *sg=1; }
  else { *mode=2;
    lin3(al,lo->al,w,wi); lin3(be,lo->be,w,wi);
    /* root w1 = (-be + i sqrt|D|)/(2 al) ; p_s at this root */
    acb_t w1,w1i; acb_init(w1); acb_init(w1i); arb_t x; arb_init(x); arb_abs(x,acb_realref(D)); arb_sqrt(x,x,prec);
    acb_neg(w1,be); arb_add(acb_imagref(w1),acb_imagref(w1),x,prec); acb_mul_2exp_si(t,al,1); acb_div(w1,w1,t,prec); acb_inv(w1i,w1,prec);
    lin3(al,lods->al,w,wi); lin3(be,lods->be,w,wi); lin3(ga,lods->ga,w,wi);
    acb_mul(t,al,w1,prec); acb_addmul(t,ga,w1i,prec); acb_add(t,t,be,prec);
    *sg = arf_sgn(arb_midref(acb_realref(t)))>0 ? 1 : -1;
    acb_clear(w1);acb_clear(w1i);arb_clear(x); }
  acb_clear(w);acb_clear(wi);acb_clear(al);acb_clear(be);acb_clear(ga);acb_clear(D);acb_clear(t);
}

#define MAXS 128
/* recursive u-panels on [f0,f1]*U , k = a + dir*u^2, singularities usg[] in units of U */
static void upanel(acc_t *ac, loc_t *lo, const arb_t a, const arb_t U, int dir, int jroot, acb_t diff[4], double f0, double f1,
                   double complex *usg, int ns, int mode, int sg, int depth) {
  double c=.5*(f0+f1), h=.5*(f1-f0); int ok=1;
  for (int i=0;i<ns && ok;i++) if (rho_of((usg[i]-c)/h)<RHOMIN) ok=0;
  if (!ok && depth<400) { upanel(ac,lo,a,U,dir,jroot,diff,f0,c,usg,ns,mode,sg,depth+1); upanel(ac,lo,a,U,dir,jroot,diff,c,f1,usg,ns,mode,sg,depth+1); return; }
  if (!ok) { fprintf(stderr,"depth\n"); exit(3); }
  arb_t u,u2,k,wt,cc,hh; arb_init(u);arb_init(u2);arb_init(k);arb_init(wt);arb_init(cc);arb_init(hh); acb_t dk[4]; for (int j=0;j<4;j++) acb_init(dk[j]);
  arb_set_d(cc,c); arb_set_d(hh,h);
  for (int i=0;i<NK;i++) {
    arb_mul(u,hh,GX+i,prec); arb_add(u,u,cc,prec); arb_mul(u,u,U,prec); arb_mul(u2,u,u,prec); if (dir<0) arb_neg(u2,u2);
    arb_add(k,a,u2,prec);
    for (int j=0;j<4;j++) acb_add_arb(dk[j],diff[j],u2,prec);
    arb_mul(wt,GW+i,hh,prec); arb_mul(wt,wt,U,prec); arb_mul(wt,wt,u,prec); arb_mul_2exp_si(wt,wt,1);
    add_node(ac,lo,k,dk,wt,mode,sg); NODES++; }
  arb_clear(u);arb_clear(u2);arb_clear(k);arb_clear(wt);arb_clear(cc);arb_clear(hh); for (int j=0;j<4;j++) acb_clear(dk[j]);
}
static void kpanel(acc_t *ac, loc_t *lo, double f0, double f1, double complex *sng, int ns, int mode, int sg, int depth) {
  double c=.5*(f0+f1), h=.5*(f1-f0); int ok=1;            /* k = 2 pi f */
  for (int i=0;i<ns && ok;i++) if (rho_of((sng[i]/(2*M_PI)-c)/h)<RHOMIN) ok=0;
  if (!ok && depth<200) { kpanel(ac,lo,f0,c,sng,ns,mode,sg,depth+1); kpanel(ac,lo,c,f1,sng,ns,mode,sg,depth+1); return; }
  if (!ok) { fprintf(stderr,"depth\n"); exit(3); }
  arb_t k,wt,cc,hh,tp; arb_init(k);arb_init(wt);arb_init(cc);arb_init(hh);arb_init(tp); acb_t dk[4]; for (int j=0;j<4;j++) acb_init(dk[j]);
  arb_set_d(cc,c); arb_set_d(hh,h); arb_const_pi(tp,prec); arb_mul_2exp_si(tp,tp,1);
  for (int i=0;i<NK;i++) { arb_mul(k,hh,GX+i,prec); arb_add(k,k,cc,prec); arb_mul(k,k,tp,prec);
    for (int j=0;j<4;j++) { acb_sub_arb(dk[j],lo->rk[j],k,prec); acb_neg(dk[j],dk[j]); }
    arb_mul(wt,GW+i,hh,prec); arb_mul(wt,wt,tp,prec); add_node(ac,lo,k,dk,wt,mode,sg); NODES++; }
  arb_clear(k);arb_clear(wt);arb_clear(cc);arb_clear(hh);arb_clear(tp); for (int j=0;j<4;j++) acb_clear(dk[j]);
}
static double complex acbd(const acb_t z) { return arf_get_d(arb_midref(acb_realref(z)),ARF_RND_NEAR)+I*arf_get_d(arb_midref(acb_imagref(z)),ARF_RND_NEAR); }

static void evalM(acb_mat_t M, const acb_t s) {
  loc_t lo, ld; acb_t z,zk[5],t,u,q; acb_init(z);acb_init(t);acb_init(u);acb_init(q); for (int k=0;k<5;k++) acb_init(zk[k]);
  acb_mul_onei(t,s); acb_exp(z,t,prec); acb_one(zk[0]); for (int k=1;k<5;k++) acb_mul(zk[k],zk[k-1],z,prec);
  acb_mul(q,zk[2],sqdet,prec);
  for (int j=0;j<3;j++) { acb_init(lo.al[j]);acb_init(lo.be[j]);acb_init(lo.ga[j]);acb_init(ld.al[j]);acb_init(ld.be[j]);acb_init(ld.ga[j]);
    for (int i=0;i<3;i++) { acb_t a,b; acb_init(a);acb_init(b);
      for (int k=0;k<5;k++) { acb_mul(t,pcoef[i][j][k],zk[k],prec); acb_add(a,a,t,prec); acb_mul_si(t,t,k-2,prec); acb_mul_onei(t,t); acb_add(b,b,t,prec); }
      acb_div(a,a,q,prec); acb_div(b,b,q,prec);
      if (i==0) { acb_set(lo.ga[j],a); acb_set(ld.ga[j],b); } else if (i==1) { acb_set(lo.be[j],a); acb_set(ld.be[j],b); } else { acb_set(lo.al[j],a); acb_set(ld.al[j],b); }
      acb_clear(a);acb_clear(b); } }
  int sreal = arb_is_zero(acb_imagref(s)); lo.isreal=sreal;
  /* quartic w^2 Delta */
  acb_poly_t P; acb_poly_init(P); acb_t c[5]; for (int m=0;m<5;m++) acb_init(c[m]);
  for (int i=0;i<3;i++) for (int j=0;j<3;j++) { acb_addmul(c[i+j],lo.be[i],lo.be[j],prec); acb_mul(t,lo.al[i],lo.ga[j],prec); acb_mul_2exp_si(t,t,2); acb_sub(c[i+j],c[i+j],t,prec); }
  for (int m=0;m<5;m++) { acb_get_mid(c[m],c[m]); acb_poly_set_coeff_acb(P,m,c[m]); }
  acb_ptr rt=_acb_vec_init(4); slong rp=2*prec+100; slong ni=acb_poly_find_roots(rt,P,NULL,20000,rp);
  if (ni<4) { fprintf(stderr,"roots not isolated %ld at s=",(long)ni); arb_fprintd(stderr,acb_realref(s),60); fprintf(stderr,"\n"); exit(2); }
  acb_poly_t dP; acb_poly_init(dP); acb_poly_derivative(dP,P,rp);
  for (int j=0;j<4;j++) { acb_get_mid(rt+j,rt+j); for (int it=0;it<3;it++) { acb_poly_evaluate(t,P,rt+j,rp); acb_poly_evaluate(u,dP,rt+j,rp); acb_div(t,t,u,rp); acb_sub(rt+j,rt+j,t,rp); acb_get_mid(rt+j,rt+j); } }
  /* k-roots */
  arb_t tp; arb_init(tp); arb_const_pi(tp,prec); arb_mul_2exp_si(tp,tp,1);
  acb_zero(u);
  int real[4]; int nr=0;
  for (int j=0;j<4;j++) { acb_init(lo.rk[j]); acb_log(t,rt+j,prec); acb_div_onei(lo.rk[j],t); acb_get_mid(lo.rk[j],lo.rk[j]);
    if (arf_sgn(arb_midref(acb_realref(lo.rk[j])))<0) arb_add(acb_realref(lo.rk[j]),acb_realref(lo.rk[j]),tp,prec);
    acb_get_mid(lo.rk[j],lo.rk[j]);
    arf_t tol; arf_init(tol); arf_set_d(tol,1.0); arf_mul_2exp_si(tol,tol,-(prec*2)/5);
    real[j] = sreal && arf_cmpabs(arb_midref(acb_imagref(lo.rk[j])),tol)<0; if (real[j]) { arb_zero(acb_imagref(lo.rk[j])); nr++; } arf_clear(tol);
    acb_add(u,u,lo.rk[j],prec); }
  acb_init(lo.CC); acb_mul_2exp_si(u,u,-1); acb_mul_onei(u,u); acb_exp(u,u,prec); acb_mul(lo.CC,c[4],u,prec); acb_mul_2exp_si(lo.CC,lo.CC,4);
  /* zeros of al, ga in the k-plane (possible poles on another sheet, only used for panel sizes) */
  double complex extra[4]; int nex=0;
  for (int v=0;v<2;v++) { double complex a0,a1,a2; if (v) { a0=acbd(lo.al[0]);a1=acbd(lo.al[1]);a2=acbd(lo.al[2]); } else { a0=acbd(lo.ga[0]);a1=acbd(lo.ga[1]);a2=acbd(lo.ga[2]); }
    double complex dd=csqrt(a1*a1-4*a2*a0); double complex r1,r2; if (cabs(-a1+dd)>cabs(-a1-dd)) r1=(-a1+dd)/(2*a2); else r1=(-a1-dd)/(2*a2); r2=a0/(a2*r1);
    extra[nex++]=-I*clog(r1); extra[nex++]=-I*clog(r2); }
  acc_t ac; for (int j=0;j<3;j++) acb_init(ac.J[j]); for (int j=0;j<5;j++) acb_init(ac.L[j]);
  /* breakpoints: real roots, and real parts of non-real roots close to the real axis */
  int nb=0; arb_t bp[8]; for (int j=0;j<8;j++) arb_init(bp[j]);
  for (int j=0;j<4;j++) { if (real[j]) { arb_set(bp[nb++],acb_realref(lo.rk[j])); continue; }
    double im=arf_get_d(arb_midref(acb_imagref(lo.rk[j])),ARF_RND_NEAR); if (fabs(im)>0.5) continue;
    if (sreal && im<0) continue;     /* s real: conjugate pairs, take one */
    arb_set(bp[nb++],acb_realref(lo.rk[j])); }
  (void)nr;
  if (nb==0) { double complex sg[MAXS]; int ns=0; for (int j=0;j<4;j++) for (int l=-1;l<=1;l++) sg[ns++]=acbd(lo.rk[j])+2*M_PI*l;
    for (int j=0;j<nex;j++) for (int l=-1;l<=1;l++) sg[ns++]=extra[j]+2*M_PI*l;
    int mode=0,sgn=1; if (sreal) { arb_t k; arb_init(k); arb_set_d(k,1.234); mode_at(&lo,&ld,k,&mode,&sgn); arb_clear(k); }
    kpanel(&ac,&lo,0,.5,sg,ns,mode,sgn,0); kpanel(&ac,&lo,.5,1,sg,ns,mode,sgn,0); }
  else {
    for (int a=0;a<nb;a++) for (int b=a+1;b<nb;b++) if (arf_cmp(arb_midref(bp[b]),arb_midref(bp[a]))<0) arb_swap(bp[a],bp[b]);
    double tiny=pow(2.,-(double)prec*0.7);
    for (int a=0;a<nb;a++) { arb_t A,B,m,len,U; arb_init(A);arb_init(B);arb_init(m);arb_init(len);arb_init(U);
      arb_set(A,bp[a]); if (a+1<nb) arb_set(B,bp[a+1]); else arb_add(B,bp[0],tp,prec);
      arb_get_mid_arb(B,B); arb_sub(len,B,A,prec); arb_mul_2exp_si(len,len,-1); arb_add(m,A,len,prec); arb_get_mid_arb(len,len);
      if (arf_get_d(arb_midref(len),ARF_RND_NEAR)<tiny) continue; arb_sqrt(U,len,prec);
      int mode=0,sgn=1; if (sreal) mode_at(&lo,&ld,m,&mode,&sgn);
      for (int side=0;side<2;side++) { int dir=side?-1:1; arb_ptr base=side?B:A;
        acb_t diff[4]; double complex us[MAXS]; int ns=0; arb_t x; arb_init(x);
        for (int j=0;j<4;j++) { acb_init(diff[j]); acb_sub_arb(diff[j],lo.rk[j],base,prec); acb_neg(diff[j],diff[j]); acb_get_mid(diff[j],diff[j]);
          for (int l=-1;l<=2;l++) {
            acb_set(t,diff[j]); acb_neg(t,t); arb_mul_si(x,tp,l,prec); acb_add_arb(t,t,x,prec); acb_div_arb(t,t,len,prec); double complex v=acbd(t)*dir;
            if (cabs(v)<tiny) continue; double complex rtv=csqrt(v); us[ns++]=rtv; us[ns++]=-rtv; } }
        double basd=arf_get_d(arb_midref(base),ARF_RND_NEAR), lend=arf_get_d(arb_midref(len),ARF_RND_NEAR);
        for (int j=0;j<nex;j++) for (int l=-1;l<=1;l++) { double complex v=(extra[j]+2*M_PI*l-basd)*dir/lend; double complex rtv=csqrt(v); if (ns<MAXS-2) { us[ns++]=rtv; us[ns++]=-rtv; } }
        upanel(&ac,&lo,base,U,dir,0,diff,0,1,us,ns,mode,sgn,0);
        for (int j=0;j<4;j++) acb_clear(diff[j]); arb_clear(x); }
      arb_clear(A);arb_clear(B);arb_clear(m);arb_clear(len);arb_clear(U); } }
  for (int j=0;j<8;j++) arb_clear(bp[j]);
  /* assemble */
  acb_mat_t Az[3][3]; for (int i=0;i<3;i++) for (int j=0;j<3;j++) { acb_mat_init(Az[i][j],4,4); acb_mat_zero(Az[i][j]);
    for (int k=0;k<4;k++) for (int r=0;r<4;r++) for (int cc=0;cc<4;cc++) acb_addmul(acb_mat_entry(Az[i][j],r,cc),acb_mat_entry(Acoef[i][j][k],r,cc),zk[k],prec); }
  acb_mat_zero(M);
  for (int r=0;r<4;r++) for (int cc=0;cc<4;cc++) { acb_ptr e=acb_mat_entry(M,r,cc);
    for (int j=0;j<3;j++) acb_addmul(e,acb_mat_entry(Az[1][j],r,cc),ac.J[j],prec);
    for (int i=0;i<3;i++) for (int j=0;j<3;j++) { acb_mul(t,lo.ga[i],acb_mat_entry(Az[2][j],r,cc),prec); acb_addmul(t,lo.al[i],acb_mat_entry(Az[0][j],r,cc),prec); acb_mul_2exp_si(t,t,1); acb_submul(e,t,ac.L[i+j],prec); }
    acb_div(e,e,q,prec); acb_div_arb(e,e,tp,prec); }
  /* clear */
  for (int i=0;i<3;i++) for (int j=0;j<3;j++) acb_mat_clear(Az[i][j]);
  for (int j=0;j<3;j++) { acb_clear(ac.J[j]); acb_clear(lo.al[j]);acb_clear(lo.be[j]);acb_clear(lo.ga[j]);acb_clear(ld.al[j]);acb_clear(ld.be[j]);acb_clear(ld.ga[j]); }
  for (int j=0;j<5;j++) { acb_clear(ac.L[j]); acb_clear(c[j]); acb_clear(zk[j]); }
  for (int j=0;j<4;j++) acb_clear(lo.rk[j]); acb_clear(lo.CC); _acb_vec_clear(rt,4); acb_poly_clear(P); acb_poly_clear(dP); arb_clear(tp);
  acb_clear(z);acb_clear(t);acb_clear(u);acb_clear(q);
}

static char buf[100000];
static void rd_arb(arb_t x) { if (scanf("%99999s",buf)!=1) exit(1); arb_set_str(x,buf,prec); arb_get_mid_arb(x,x); }
static void pr_mat(const acb_mat_t M, int dig) { for (int r=0;r<4;r++) for (int c=0;c<4;c++) { arb_printn(acb_realref(acb_mat_entry(M,r,c)),dig,ARB_STR_NO_RADIUS); printf(" "); arb_printn(acb_imagref(acb_mat_entry(M,r,c)),dig,ARB_STR_NO_RADIUS); printf("\n"); } }

static void addF(acb_mat_t S, const arb_t s, const arb_t w) { acb_mat_t M,N,H; acb_mat_init(M,4,4);acb_mat_init(N,4,4);acb_mat_init(H,4,4); acb_t sc; acb_init(sc); acb_set_arb(sc,s);
  evalM(M,sc); for (int r=0;r<4;r++) for (int c=0;c<4;c++) acb_get_mid(acb_mat_entry(M,r,c),acb_mat_entry(M,r,c));
  acb_mat_inv(N,M,prec); acb_mat_conjugate_transpose(H,N); acb_mat_mul(H,H,N,prec); acb_mat_scalar_mul_arb(H,H,w,prec); acb_mat_add(S,S,H,prec);
  acb_mat_clear(M);acb_mat_clear(N);acb_mat_clear(H);acb_clear(sc); }

int main(void) {
  long pr; if (scanf("%ld %d",&pr,&NK)!=2) return 1; prec=pr;
  GX=_arb_vec_init(NK); GW=_arb_vec_init(NK); gauss(GX,GW,NK);
  acb_mat_t C; acb_mat_init(C,4,4); for (int r=0;r<4;r++) for (int c=0;c<4;c++) { rd_arb(acb_realref(acb_mat_entry(C,r,c))); rd_arb(acb_imagref(acb_mat_entry(C,r,c))); }
  setup_coin(C);
  int dig=(int)(prec*0.30103)-5; char cmd[16];
  while (scanf("%15s",cmd)==1) {
    if (cmd[0]=='M') { acb_t s; acb_init(s); rd_arb(acb_realref(s)); rd_arb(acb_imagref(s)); acb_mat_t M; acb_mat_init(M,4,4); NODES=0; evalM(M,s); pr_mat(M,dig); fprintf(stderr,"nodes %ld\n",NODES); acb_mat_clear(M); acb_clear(s); fflush(stdout); }
    if (cmd[0]=='I') { int n; if (scanf("%d",&n)!=1) return 1; acb_mat_t S; acb_mat_init(S,4,4); acb_mat_zero(S); long ev=0;
      for (int i=0;i<n;i++) { char ty[8]; if (scanf("%7s",ty)!=1) return 1;
        if (ty[0]=='L') { arb_t c,d,h,m,s,w; arb_init(c);arb_init(d);arb_init(h);arb_init(m);arb_init(s);arb_init(w); int nn; rd_arb(c); rd_arb(d); if (scanf("%d",&nn)!=1) return 1;
          static arb_ptr X=NULL,W=NULL; static int have=0; if (have!=nn) { if (X) { _arb_vec_clear(X,have); _arb_vec_clear(W,have);} X=_arb_vec_init(nn); W=_arb_vec_init(nn); gauss(X,W,nn); have=nn; }
          arb_sub(h,d,c,prec); arb_mul_2exp_si(h,h,-1); arb_add(m,c,h,prec);
          for (int j=0;j<nn;j++) { arb_mul(s,h,X+j,prec); arb_add(s,s,m,prec); arb_get_mid_arb(s,s); arb_mul(w,W+j,h,prec); addF(S,s,w); ev++; }
          arb_clear(c);arb_clear(d);arb_clear(h);arb_clear(m);arb_clear(s);arb_clear(w); }
        if (ty[0]=='E') { arb_t s0,len,s,w,v,e,a,b,pi; arb_init(s0);arb_init(len);arb_init(s);arb_init(w);arb_init(v);arb_init(e);arb_init(a);arb_init(b);arb_init(pi); double h,cut; rd_arb(s0); rd_arb(len); if (scanf("%lf %lf",&h,&cut)!=2) return 1;
          arb_const_pi(pi,prec);
          /* sigma = len/(1+exp(pi sinh v)), d sigma = len pi cosh v e/(1+e)^2 ; cut: decimal digits at the singular end */
          double vmax=asinh(cut*log(10.)/M_PI); int J=(int)ceil(vmax/h);
          for (int j=-J;j<=J;j++) { arb_set_d(v,h); arb_mul_si(v,v,j,prec); arb_sinh_cosh(a,b,v,prec); arb_mul(a,a,pi,prec); arb_exp(e,a,prec); arb_add_ui(a,e,1,prec); arb_div(s,len,a,prec); arb_mul(w,s,b,prec); arb_mul(w,w,pi,prec); arb_mul(w,w,e,prec); arb_div(w,w,a,prec); arb_abs(w,w); arb_set_d(b,h); arb_mul(w,w,b,prec); arb_add(s,s0,s,prec); arb_get_mid_arb(s,s); addF(S,s,w); ev++; }
          arb_clear(s0);arb_clear(len);arb_clear(s);arb_clear(w);arb_clear(v);arb_clear(e);arb_clear(a);arb_clear(b);arb_clear(pi); }
      }
      pr_mat(S,dig); fprintf(stderr,"evals %ld nodes %ld\n",ev,NODES); fflush(stdout); acb_mat_clear(S); }
  }
  flint_cleanup(); return 0;
}
