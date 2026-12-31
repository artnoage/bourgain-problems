"""Audit B: identities of the second derivation of Section 7 (no use of (H)); z in R^d x [0,inf). No part of a proof."""
import numpy as np
rng = np.random.default_rng(5)
def J(v): return v/(v@v)
class M:
    def __init__(s, p, q, lam, O): s.p, s.q, s.lam, s.O = p, q, lam, O
    def ext(s, z):                                   # Poincare extension to R^d x [0,inf)
        d = len(s.p); w = z-np.append(s.q, 0.); w = w/(w@w)
        return np.append(s.p, 0.)+s.lam*np.append(s.O@w[:d], w[d])
    def der(s, z): w = z-np.append(s.q, 0.); return s.lam/(w@w)
    def inv(s): return M(s.q, s.p, s.lam, s.O.T)
def R(v): return np.eye(len(v))-2*np.outer(v, v)/(v@v)
def mul(g, h):
    e = h.p-g.q; return M(g.p+g.lam*g.O@J(h.p-g.q), h.q+h.lam*h.O.T@J(g.q-h.p), g.lam*h.lam/(e@e), g.O@R(e)@h.O)
def rnd(d, lam):
    O = np.linalg.qr(rng.normal(size=(d, d)))[0]
    if rng.random() < .5: O[:, 0] *= -1
    return M(rng.uniform(-1, 1, d)+3*np.eye(d)[0], rng.uniform(-1, 1, d)-3*np.eye(d)[0], lam, O)
err = {}
def rec(k, v): err[k] = max(err.get(k, 0), abs(v))
for d in (4, 6, 8):
    for _ in range(400):
        g, j = rnd(d, .3), rnd(d, .3)
        z, w = np.append(rng.normal(size=d), abs(rng.normal())), np.append(rng.normal(size=d), abs(rng.normal()))
        gz, gw = g.ext(z), g.ext(w)
        rec("(C1) |gz-gw|^2", ((gz-gw)@(gz-gw))/(g.der(z)*g.der(w)*((z-w)@(z-w)))-1)
        rec("(C1) height", gz[d]/(g.der(z)*z[d])-1)
        jg = mul(j, g); rec("composition", np.linalg.norm(jg.ext(z)-j.ext(gz)))
        qj = np.append(j.q, 0.); gi = g.inv(); u = z-gi.ext(qj)
        rec("|(jg)'(z)|=lam_j|(g^-1)'(q_j)||z-g^-1(q_j)|^-2", jg.der(z)/(j.lam*gi.der(qj)/(u@u))-1)
for k, v in err.items(): print(f"{k:55s} {v:.1e}")
