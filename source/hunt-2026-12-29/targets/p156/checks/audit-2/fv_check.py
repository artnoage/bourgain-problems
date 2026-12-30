import numpy as np
# (a) oscillation of arctan of (0.1), minimised over x_*  (v=cos)
v=lambda x: np.cos(2*np.pi*x)
Y=(np.arange(0,1,1/4001)+0.000123)%1
def osc(v,xs,om):
    a=v(xs+Y)-v(xs); b=v(xs+om-Y)-v(xs)
    with np.errstate(divide='ignore',invalid='ignore'):
        g=1/a+1/b
    t=np.arctan(g); return t.max()-t.min()
xs=np.linspace(-0.5,0.5,4001)
for om in [0.5,(5**.5-1)/2,2**.5-1,0.3,0.1,0.03,0.01,0.0]:
    o=np.array([osc(v,x,om) for x in xs]); i=o.argmin()
    print("om=%.5f min osc=%.6g at x*=%.5f"%(om,o[i],xs[i]))
# (b) the example v = sin 2 pi x + 4/5 sin 4 pi x: (0.1) vanishes identically for om=-2x*, cos 2 pi x* = -5/8
v2=lambda x: np.sin(2*np.pi*x)+0.8*np.sin(4*np.pi*x)
xst=np.arccos(-5/8)/(2*np.pi)
for x0 in (xst,-xst):
    om=-2*x0
    a=v2(x0+Y)-v2(x0); b=v2(x0+om-Y)-v2(x0)
    print("v(x*)=%.2e"%v2(x0),"om mod 1=%.6f"%(om%1),"max|(0.1)| away from poles:",np.max(np.abs((1/a+1/b)[np.abs(a)>1e-3])))
