"""Are the outliers in check_forced.py due to a small leading term C?  Normalised error  |B-C| * pi j^3 / max|v_i near j/2|  must be bounded, and
 |C| pi j^2 / max|v_i| must be small exactly for the outliers."""
import numpy as np
def BC(V, j):
    W1 = V((j+1)//2)-V((j-1)//2); W3 = V((j+3)//2)-V((j-3)//2)
    B = (3*W1/(j**2-1)-W3/(j**2-9))/(2*np.pi) - 3/np.pi*(W1/(j**2-1) - (V((j+3)//2)-V((j+1)//2))/(2*((j+2)**2-1)) - (V((j-1)//2)-V((j-3)//2))/(2*((j-2)**2-1)))
    C = (V((j+3)//2)-3*V((j+1)//2)+3*V((j-1)//2)-V((j-3)//2))/(np.pi*j**2)
    return B, C
print("the potentials of check_forced.py (seeds 0..5): relative error |B/C-1| and size of the leading term |C| pi j^2/max|v|")
for j in (21, 51, 101, 201, 401):
    row = []
    for s in range(6):
        r = np.random.default_rng(s); v = 1e-4*r.uniform(-1,1,300)*np.arange(1,301)**-1.5
        V = lambda i: v[i-1]
        B, C = BC(V, j); m = max(abs(V(i)) for i in ((j-3)//2,(j-1)//2,(j+1)//2,(j+3)//2))
        row.append(f"{abs(B/C-1):.3f}/{abs(C)*np.pi*j*j/m:.2f}")
    print(f" j={j}: ", "  ".join(row))
print("20000 random (v_{(j-3)/2},..,v_{(j+3)/2}) per j: max of the normalised error, median of |B/C-1|*j")
r = np.random.default_rng(1)
for j in (21, 101, 401, 1601, 6401):
    w = r.uniform(-1,1,(20000,4)); idx = {(j-3)//2:0,(j-1)//2:1,(j+1)//2:2,(j+3)//2:3}
    B, C = BC(lambda i: w[:,idx[i]], j)
    print(f" j={j}: max |B-C| pi j^3/max|v| = {np.max(abs(B-C)*np.pi*j**3/abs(w).max(1)):.2f},  median |B/C-1|*j = {np.median(abs(B/C-1))*j:.2f}")
