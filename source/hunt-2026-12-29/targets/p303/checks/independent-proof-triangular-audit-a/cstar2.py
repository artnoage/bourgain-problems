import numpy as np, subprocess
C=np.array([[-1,-2,-2],[-2,2,-1],[-2,-1,2]])/3
for args in (("16","20","46","30"),("24","28","46","36")):
    l=" ".join("%.17g %.17g"%(x,0) for x in C.ravel())+" 2 0 %.17g\n"%(np.pi/3)
    v=np.array(subprocess.run(["./rmat2",*args],input=l,capture_output=True,text=True).stdout.split(),float); R=(v[0::2]+1j*v[1::2]).reshape(3,3)
    print(args,"eigenvalues of R(C_*):",np.linalg.eigvalsh((R+R.conj().T)/2),"herm defect %.1e"%np.max(abs(R-R.conj().T)))
