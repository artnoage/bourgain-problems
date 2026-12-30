from t4 import *
from multiprocessing import Pool
def job(a):
    M,tt,E,nodes=a; o=run(M,(0.1234,tt),E,nodes=nodes); return a,o
if __name__=="__main__":
    jobs=[(M,tt,E,nodes) for E in (-0.4514,11.4761) for M in (16,24,32,40,48,56,64) for tt in (0.37,) for nodes in (80,240)]
    with Pool(8) as p:
        for a,o in p.imap(job,jobs):
            print("E=%.4f M=%d t=%.2f nodes/arc=%d"%(a[2],a[0],a[1],a[3]),"err %.1e |g| %.2f residues %.0e %.0e ||PA d-d|| %.0e"%(o['err'],o['norm'],o['resu'],o['resw'],o['PAd'])); sys.stdout.flush()
