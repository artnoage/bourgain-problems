// Direct evolution of the absorbed walk QU for an arbitrary coin (double precision), returns partial sums of R(C). Auditor B.
// input: N, then lines of 18 numbers (re im, row by row); output: eigenvalue-ready R matrices at N/2 and N
#include <cstdio>
#include <cstdlib>
#include <complex>
#include <vector>
#include <cstring>
using namespace std;
typedef complex<double> Z;
int main(int argc, char** argv) {
    int N = atoi(argv[1]); double c[18]; int id = 0;
    while (true) {
        for (int i = 0; i < 18; i++) if (scanf("%lf", c+i) != 1) return 0;
        Z C[3][3]; for (int i = 0; i < 9; i++) C[i/3][i%3] = Z(c[2*i], c[2*i+1]);
        int L = N+2; 
        vector<double> A((size_t)L*L*18, 0.0), B((size_t)L*L*18, 0.0);
        // state index [n1][n2][channel][init][re/im]
        auto at = [&](vector<double>& V, int a, int b) { return &V[((size_t)a*L+b)*18]; };
        for (int j = 0; j < 3; j++) at(A,0,0)[(j*3+j)*2] = 1;
        Z R[3][3]; memset((void*)R, 0, sizeof R);
        double cr[3][3], ci[3][3]; for (int i=0;i<3;i++) for (int j=0;j<3;j++) { cr[i][j]=C[i][j].real(); ci[i][j]=C[i][j].imag(); }
        for (int n = 1; n <= N; n++) {
            #pragma omp parallel for schedule(static)
            for (int a = 0; a <= n; a++) memset(at(B,a,0), 0, sizeof(double)*18*(n+1-a+0));
            // gather form: B[a][b][ch] = (C A[prev])[ch] ; prev = (a,b) for ch 0, (a-1,b) for ch 1, (a,b-1) for ch 2 ; prev must satisfy a'+b' <= n-1
            #pragma omp parallel for schedule(static)
            for (int a = 0; a <= n; a++) for (int b = 0; b <= n-a; b++) {
                double* o = at(B,a,b);
                for (int ch = 0; ch < 3; ch++) {
                    int pa = a-(ch==1), pb = b-(ch==2); if (pa < 0 || pb < 0 || pa+pb > n-1) continue;
                    double* p = at(A,pa,pb);
                    for (int in = 0; in < 3; in++) { double re = 0, im = 0;
                        for (int k = 0; k < 3; k++) { double x = p[(k*3+in)*2], y = p[(k*3+in)*2+1]; re += cr[ch][k]*x-ci[ch][k]*y; im += cr[ch][k]*y+ci[ch][k]*x; }
                        o[(ch*3+in)*2] = re; o[(ch*3+in)*2+1] = im; }
                }
            }
            if (n%3 == 0) { double* o = at(B,n/3,n/3); Z a[3][3];
                for (int i=0;i<3;i++) for (int j=0;j<3;j++) a[i][j] = Z(o[(i*3+j)*2], o[(i*3+j)*2+1]);
                for (int i=0;i<3;i++) for (int j=0;j<3;j++) for (int k=0;k<3;k++) R[i][j] += conj(a[k][i])*a[k][j];
                memset(o, 0, sizeof(double)*18); }
            A.swap(B);
            if (n == N/2 || n == N) { printf("%d %d", id, n); for (int i=0;i<3;i++) for (int j=0;j<3;j++) printf(" %.12g %.12g", R[i][j].real(), R[i][j].imag()); printf("\n"); fflush(stdout); }
        }
        id++;
    }
}
