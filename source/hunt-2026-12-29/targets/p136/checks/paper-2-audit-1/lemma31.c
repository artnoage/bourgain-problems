// exhaustive test of Lemma 3.1(i) for all sextics with support in [-R,R], plus extremal ratios; usage: ./lemma31 200
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static long isq(long x){ long r=(long)floor(sqrt((double)x)); while(r*r>x) r--; while((r+1)*(r+1)<=x) r++; return r; }
static int cmp(const void*a,const void*b){ int x=abs(*(int*)a),y=abs(*(int*)b); return y-x; }
int main(int argc,char**argv){
  int R=atoi(argv[1]); long cnt=0,viol=0,c1=0,c2=0; double minr4=1e9, minr2=1e9; double minmax=1e9;
  int best[6];
  for(int a=-R;a<=R;a++) for(int b=a;b<=R;b++) for(int c=b;c<=R;c++)
   for(int d=a+1;d<=R;d++){
     long S=(long)a+b+c-d, Q=(long)a*a+(long)b*b+(long)c*c-(long)d*d;
     long D=2*Q-S*S; if(D<0) continue; long r=isq(D); if(r*r!=D) continue;
     if(((S-r)%2+2)%2) continue; long e=(S-r)/2, f=(S+r)/2;
     if(e<d||f>R) continue;
     int n[3]={a,b,c}, m[3]={d,(int)e,(int)f}; int ok=1;
     for(int i=0;i<3;i++)for(int j=0;j<3;j++) if(n[i]==m[j]) ok=0;
     if(!ok) continue; cnt++;
     int q[6]={a,b,c,d,(int)e,(int)f}; qsort(q,6,sizeof(int),cmp);
     double x=abs(q[0]); if(x<1){viol++;continue;}
     if(8*abs(q[2])>=x) c1++;
     else { c2++; double r4=abs(q[3])/sqrt(x), r2=abs(q[1])/x; if(r4<minr4){minr4=r4; for(int i=0;i<6;i++)best[i]=q[i];} if(r2<minr2)minr2=r2;
       if(!(abs(q[1])>x/2 && abs(q[3])>0.24*sqrt(x))) viol++; }
   }
  printf("R=%d sextics (up to sign) %ld, first case %ld, second case %ld, violations %ld; in the second case min |q4|/sqrt x = %.4f (at %d %d %d %d %d %d), min |q2|/x = %.4f\n",R,cnt,c1,c2,viol,minr4,best[0],best[1],best[2],best[3],best[4],best[5],minr2);
}
