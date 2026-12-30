"""1.3 item 3:  <psi_j, psi_1^3> for V_1=0, odd j.
 A = numeric (Galerkin eigenfunctions), B = exact first-order expression in v (derived by hand), C = leading term for large j (the formula in the text).
 B = (1/2pi)[3 W1/(j^2-1) - W3/(j^2-9)] - (3/pi)[ W1/(j^2-1) - (v_{(j+3)/2}-v_{(j+1)/2})/(2((j+2)^2-1)) - (v_{(j-1)/2}-v_{(j-3)/2})/(2((j-2)^2-1)) ],
 W1 = v_{(j+1)/2}-v_{(j-1)/2}, W3 = v_{(j+3)/2}-v_{(j-3)/2}."""
import numpy as np
def run(A, nv, eps, seed, js):
    r = np.random.default_rng(seed)
    v = eps*r.uniform(-1,1,nv)*np.arange(1,nv+1)**-1.5
    a = np.arange(1,A+1)
    H = np.diag(a.astype(float)**2)
    vv = np.zeros(2*A+2); vv[1:nv+1] = v
    S = a[:,None]+a[None,:]; D = abs(a[:,None]-a[None,:])
    H += np.where(S%2==0, vv[S//2], 0) - np.where((D%2==0)&(D>0), vv[D//2], 0)
    _, U = np.linalg.eigh(H); U *= np.sign(np.diag(U))[None,:]
    x = (np.arange(4*A)+.5)*np.pi/(4*A)
    phi = np.sqrt(2/np.pi)*np.sin(np.outer(x,a))
    p1 = phi@U[:,0]
    V = lambda i: vv[i] if i >= 1 else 0.0
    out = []
    for j in js:
        num = np.pi/(4*A)*np.sum((phi@U[:,j-1])*p1**3)
        W1 = V((j+1)//2)-V((j-1)//2); W3 = V((j+3)//2)-V((j-3)//2)
        B = (3*W1/(j**2-1)-W3/(j**2-9))/(2*np.pi) - 3/np.pi*(W1/(j**2-1) - (V((j+3)//2)-V((j+1)//2))/(2*((j+2)**2-1)) - (V((j-1)//2)-V((j-3)//2))/(2*((j-2)**2-1)))
        C = (V((j+3)//2)-3*V((j+1)//2)+3*V((j-1)//2)-V((j-3)//2))/(np.pi*j**2)
        out.append((j, num, B, C))
    return out
print("small j: numeric against the exact first-order expression B, as v -> 0")
for eps in (1e-2, 1e-3, 1e-4):
    print(f" v~{eps:.0e}:", ", ".join(f"j={j}: A/B={n/B:.5f}" for j,n,B,C in run(80,20,eps,3,(5,7,11,15,21))))
print("large j, 6 random potentials, v~1e-4: A/B and the median over the potentials of |A/C-1| * j")
js = (21, 51, 101, 201, 401)
res = [run(700, 300, 1e-4, s, js) for s in range(6)]
for i, j in enumerate(js):
    ab = [abs(r[i][1]/r[i][2]-1) for r in res]; ac = [abs(r[i][1]/r[i][3]-1) for r in res]
    print(f" j={j}: max|A/B-1|={max(ab):.1e}  |A/C-1| per potential: {np.array2string(np.array(ac),precision=3)}  median*j={np.median(ac)*j:.2f}")
