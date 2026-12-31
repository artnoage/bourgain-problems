# Direct evolution of the walk with absorption at the site 0. It needs the program walk: gcc -O3 -fopenmp walk.c -o walk -lm
import numpy as np, subprocess, sys
def walk(C,N):
    inp=' '.join('%.17g %.17g'%(z.real,z.imag) for z in np.asarray(C,complex).reshape(-1))
    out=subprocess.run(['./walk',str(N)],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
    a={}
    for l in out:
        t=l.split(); n=int(t[0]); v=np.array(list(map(float,t[1:])))
        a[n]=(v[0::2]+1j*v[1::2]).reshape(3,3)
    return a
def R_partial(C,N,marks=()):
    a=walk(C,N); R=np.zeros((3,3),complex); res={}
    for n in sorted(a):
        R=R+a[n].conj().T@a[n]
        if n in marks: res[n]=R.copy()
    return R,res,a
if __name__=='__main__':
    Css=np.array([[-1,-2,-2],[-2,2,-1],[-2,-1,2]])/3.
    Cs=np.array([[-2,-3,-6],[-3,6,-2],[-6,-2,3]])/7.
    w=np.exp(2j*np.pi/3); F=np.array([[w**(i*j) for j in range(3)] for i in range(3)])/np.sqrt(3)
    G=2/3.*np.ones((3,3))-np.eye(3)
    N=int(sys.argv[1])
    for name,C in [('Grover',G),('C_* (Theorem 2)',Css),('another reflection, not used in the text',Cs),('Fourier',F)]:
        assert np.allclose(C.conj().T@C,np.eye(3))
        R,res,a=R_partial(C,N,marks=(N//3//2*3,))
        print(name); 
        for n,Rn in res.items(): print('  N=%d eig'%n,np.linalg.eigvalsh(Rn))
        ev,vec=np.linalg.eigh(R)
        print('  N=%d eig'%N,ev); print(np.round(R,6))
