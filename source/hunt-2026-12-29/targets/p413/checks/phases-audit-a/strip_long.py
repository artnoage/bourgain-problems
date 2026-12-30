from strip_lyap import lyap
from multiprocessing import Pool
def job(a):
    u,d,W,th,nc=a; return a,lyap(u+d,20.,{0:u},W,.5,th,ncell=nc)
if __name__=="__main__":
    L=[(14.,d,W,th,60000) for d in (-0.0024,-0.0107,-0.0557) for W in (1,3) for th in (0.1234,0.777)]+[(50.,d,W,0.1234,60000) for d in (0.0068,0.0698,0.1384) for W in (1,3)]
    with Pool(8) as p:
        for a,l in p.imap(job,L): print(a,'L=%.6f'%l)
