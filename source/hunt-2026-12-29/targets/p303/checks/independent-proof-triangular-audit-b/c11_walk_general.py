import numpy as np, subprocess, sys
def run(coins, N):
    inp = "\n".join(" ".join("%.17g %.17g" % (z.real, z.imag) for z in np.asarray(C, dtype=complex).ravel()) for C in coins)
    out = subprocess.run(["./walk", str(N)], input=inp, capture_output=True, text=True).stdout
    res = {}
    for l in out.splitlines():
        p = l.split(); v = np.array([float(x) for x in p[2:]]); res[(int(p[0]), int(p[1]))] = (v[::2]+1j*v[1::2]).reshape(3,3)
    return res
if __name__ == '__main__':
    N = 900
    om = np.exp(2j*np.pi/3)
    G = np.array([[-1,2,2],[2,-1,2],[2,2,-1]])/3
    Fo = np.array([[1,1,1],[1,om,om.conjugate()],[1,om.conjugate(),om]])/np.sqrt(3)
    C0 = np.array([[0,0,np.sqrt(2)],[1,1,0],[1,-1,0]])/np.sqrt(2)
    Cs = np.array([[-1,-2,-2],[-2,2,-1],[-2,-1,2]])/3
    r = run([G,Fo,C0,Cs], N)
    for i, nm in enumerate(("Grover","Fourier","C_0^3","C_*")):
        for n in (N//2, N): print("%-8s steps %4d eigenvalues of R:" % (nm, n), np.round(np.linalg.eigvalsh(r[(i,n)]), 5))
