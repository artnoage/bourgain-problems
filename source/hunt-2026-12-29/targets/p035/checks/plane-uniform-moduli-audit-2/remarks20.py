"""Numerical look (no proof) at remarks (20.1) and (20.3): sup |D alpha|/alpha, |d_n alpha|/alpha, and the constants of Theorem 7(a),(b) for delta_0 = 1/2."""
import numpy as np, time
from law import *
from test_law import bumps, haar_h
from linear_ops import backward, forward_law, psi_window

def look(name, lam0, nmin, nmax=2.0, dn=0.1, R0=6.0, pts=(0.25,0.27,0.29,0.4,0.6,0.77), nbars=(-20,-14,-9,-6,-2,1)):
    Ny=len(lam0); dy=1.0/Ny; sg=make_sgrid(nmin,nmax,dn); ng=np.log(sg)
    V,LAM,AL,GG,QB,XX=forward(lam0,np.zeros((1,Ny)),sg,dy,24.0,5)
    geo=geometry(V,sg,dy); l=geo['l']; Vg=np.maximum(geo['V'],0)
    al=0.5*(AL+np.roll(AL,1,1))
    Dal=(AL-np.roll(AL,1,1))/dy*l
    k0=20
    r1=np.abs(Dal/al)[k0:].max()
    dnal=np.abs(np.diff(np.log(al),axis=0)/np.diff(ng)[:,None])[k0:].max()
    zero=np.zeros_like(Vg); K=len(sg); ra=rb=0
    for nb_ in nbars:
        if nb_<ng[0]+3: continue
        kb=int(np.searchsorted(ng,nb_-1e-9))
        for y0 in pts:
            j0=int(round(y0*Ny))%Ny; psi=psi_window(l[kb],dy,j0,R0)
            J=np.zeros((K,Ny)); backward(geo['c'],Vg,zero,sg,dy,psi,0.5,kb,J)
            W=np.zeros((K,Ny)); backward(geo['c'],Vg,al*J,sg,dy,np.zeros(Ny),1.0,kb,W)
            rb=max(rb,(W[:kb]/J[:kb]).max())
            for ys in pts:
                js=int(round(ys*Ny))%Ny; w0=np.zeros(Ny); w0[js]=1/dy
                w=np.zeros((K,Ny)); forward_law(geo['c'],zero,sg,dy,w0,5,kb,w)
                I=(((w*al*J)[5:kb]).sum(1)*dy*np.diff(ng)[5:kb]).sum(); ra=max(ra,I/((w[kb]*psi).sum()*dy))
    print('%-34s sup|D log alpha| = %.3f  sup|d_n log alpha| = %.3f   Thm 7(a), delta_0=1/2: %.3f   Thm 7(b): %.3f'%(name,r1,dnal,ra,rb),flush=True)

Ny=2048; rng=np.random.default_rng(5)
look('uniform',np.ones(Ny),np.log(1e-9))
for rat in (1,1e-2,1e-4,1e-8): look('two masses, ratio %.0e'%rat,bumps(Ny,[0.25,0.29],[1.0,rat],0.0015,1e-10),np.log(1e-12))
look('four masses 1,1e-6,1e-3,1e-9',bumps(Ny,[0.25,0.27,0.4,0.77],[1.0,1e-6,1e-3,1e-9],0.0015,1e-13),np.log(1e-14))
c=[0.0]
for lev in range(1,6): c=[x+e*0.75*4.0**(-(lev-1)) for x in c for e in (0,1)]
c=np.array(c)*0.9+0.02; p2=[c[0],c[3],c[10],c[17],0.5,c[-1]]
look('Cantor 5, masses 1..1e-10',bumps(Ny,c,10.0**(-10*rng.random(len(c))),0.0012,1e-14),np.log(1e-14),pts=p2)
look('Cantor 5, equal',bumps(Ny,c,np.ones(len(c)),0.0012,1e-14),np.log(1e-14),pts=p2)
