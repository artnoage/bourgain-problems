"""Step B, 5.6(2)-(5): geometry of cells and sheets, (5.4)-(5.8), carriers, by evaluation at random points of Omega."""
import numpy as np, math, itertools, random
from model import *
rng = np.random.default_rng(11)

def random_point(S, mode):
    """a random point of Omega: choose w, and p_i = (n_i - w + s_i)/M with s_i in (eps/2, 1-eps/2)"""
    M = S.M; e = S.eps
    while True:
        if mode == 0: t = rng.uniform(-.11, .11)
        else: t = rng.choice([.35, .65]) + rng.uniform(-.05, .05)
        A = rng.random(S.n_hat); w = rng.random()
        if mode == 0 and rng.random() < .6:                       # a'' near a0 or near its translates (mixed U)
            A[:S.m2] = (S.st.a0 + .5 * rng.integers(0, 2, S.m2) + rng.uniform(-.3, .3, S.m2)) % 1
        p = S.p_of(t % 1.0, A)
        if S.omega(w, p) > e / 2: return t % 1.0, A, w

def main():
  for m2 in (1, 2):
      S = StepB(m2=m2, sigma=2)
      print("m''=%d: D=%d, q=%d, eps=%.2e, |K^|=%d" % (m2, S.D, S.W.q, S.eps, 2 ** S.n_hat))
      # --- state: (S6), |x|,|y|<=1, vanishing near F
      T = rng.random(20000); Aa = rng.random((20000, m2))
      K = 0.5 * ((np.arange(S.nK)[:, None] >> np.arange(m2)) & 1)
      acc = 0
      for k in K:
          x, y = S.st.xy(T, (Aa + k) % 1); acc = acc + x * y
          assert max(abs(x).max(), abs(y).max()) <= 1
          near = S.st.inF(T, (Aa + k) % 1, 4 * S.st.r0); assert (x[near] == 0).all() and (y[near] == 0).all()
      assert abs(acc).max() < 1e-14
      # --- geometry: the sheet number is constant along paths inside a cell; diameter <= 2/M; Lambda is injective on a sheet
      for trial in range(300):
          i0 = rng.integers(S.M); n = rng.integers(0, S.M, S.D); k = rng.integers(0, 2, S.n_hat)
          pts = []
          for step in range(12):
              w = (i0 + rng.uniform(S.eps / 2, 1 - S.eps / 2)) / S.M
              s = rng.uniform(S.eps / 2, 1 - S.eps / 2, S.D)
              pt = (n - w + s) / S.M
              t = pt[0] % 1.0; A = (pt[1:] / 2 + k / 2) % 1.0
              assert S.omega(w, S.p_of(t, A)) > S.eps / 2 * (1 - 1e-6)
              key, z = S.cell_and_sheet(t, A, w)
              assert key == (i0,) + tuple(n) and z == (k << np.arange(S.n_hat)).sum()
              pts.append(np.concatenate([[t], A, [w]]))
          P = np.array(pts); dd = max(dist(P[i] - P[j]).max() for i in range(12) for j in range(i))
          assert dd <= 2 / S.M
      # --- identities at random points
      stats = dict(n_mixed=0, worst57=0, worstsum=0, max_err=0, C_K=0)
      ntypes = {1: 0, 2: 0, 'Q': 0, 'H': 0}
      for trial in range(400):
          t, A, w = random_point(S, trial % 2)
          delta1 = float(rng.choice([1e-1, 1e-2, 1e-4]))
          O = S.orbit(t, A, w, delta1); d = O['d']; N = 2 ** S.n_hat; nK = S.nK; nS = S.nS
          idx = np.arange(N); z = O['z']
          if 0 < d['U'].sum() < nK: stats['n_mixed'] += 1
          # sums over K-orbits (low bits of the shift index)
          Ksum = lambda F: F.reshape(-1, nK).sum(1)
          assert abs(Ksum(O['x'] * O['y'])).max() < 1e-13 and abs(Ksum(O['xo'] * O['yo'])).max() == 0 and abs(Ksum(O['r'])).max() < 1e-13
          # (5.5): averages/invariance under the K_sigma's
          Fq = O['qs'].reshape(nS, nS, nK); Fh = O['hs'].reshape(nS, nS, nK)     # index [kappa_H, kappa_Q, kappa]
          assert abs(Fq.mean(1)).max() == 0 and abs(Fq - Fq[:1]).max() == 0
          assert abs(Fh.mean(0)).max() == 0 and abs(Fh - Fh[:, :1]).max() == 0
          assert abs((O['q0'] * O['h0']).sum()) == 0                              # (5.6)
          # sum of the products of the carriers
          s = (O['A'] * O['B']).sum(0); target = -O['qs'] * O['ey'] - O['ex'] * O['hs'] - O['r']
          stats['worstsum'] = max(stats['worstsum'], abs(s - target).max())
          assert (O['A'][:, ~O['U']] == 0).all() and (O['B'][:, ~O['U']] == 0).all()
          # parities
          for tau in range(1, nK):
              sh = idx ^ tau
              assert abs(O['A'][1 + tau] - O['A'][1 + tau][sh]).max() == 0 and abs(O['B'][1 + tau] + O['B'][1 + tau][sh]).max() < 1e-12
          # (5.7) by enumeration of the translations of the b^nu
          nb = len(O['A'])
          r4 = [rho((rng.random(2) + 0.5 * np.array([[0, 0], [0, 1], [1, 0], [1, 1]])) % 1) for _ in range(nb)]
          for q in r4: assert abs(q.mean()) < 1e-12 and abs((q ** 2).mean() - 1) < 1e-12
          combos = np.array(list(itertools.product(*r4)))                         # (4^nb, nb)
          xh = O['x'] + O['qs'] + combos @ O['A']; yh = O['y'] + O['hs'] + combos @ O['B']
          stats['worst57'] = max(stats['worst57'], abs((xh * yh).mean(0) - O['q0'] * O['h0']).max() * 1.0)
          # (5.8) in the form: bound with the true sup of |eps_x|,|eps_y| in place of delta_1 alpha
          e1 = max(abs(O['ex']).max(), abs(O['ey']).max())
          stats['max_err'] = max(stats['max_err'], e1)
          for v in d['gad'].values(): ntypes[v[0]] += 1
      print("   ", stats, "gadget sheets by type:", ntypes)
      # (5.8) with small delta_1: x°, y° := exact dyadic approximations with error <= delta_1 (one cell, sigma free, no enumeration of K_sigma)
      from lem43 import lemma43
      worst = 0
      for trial in range(300):
          delta1 = float(rng.choice([1e-2, 1e-3, 1e-4])); lam = math.sqrt(delta1)
          t, A, w = random_point(S, 1)
          x, y = S.st.xy(np.full(S.nK, t), (A[:m2] + K) % 1)
          # rational isotropic data near (x,y)
          X = [Fr(round(v * 4096), 4096) for v in x]; Y = [Fr(round(v * 4096), 4096) for v in y]
          k1 = max(range(S.nK), key=lambda k: abs(X[k]))
          if X[k1] == 0: continue
          Y[k1] = -sum(X[k] * Y[k] for k in range(S.nK) if k != k1) / X[k1]
          if abs(Y[k1]) > 1: continue
          xo, yo, sg = lemma43(X, Y, Fr(delta1).limit_denominator(10**6) / 2)
          xo = np.array([float(v) for v in xo]); yo = np.array([float(v) for v in yo])
          x = np.array([float(v) for v in X]); y = np.array([float(v) for v in Y])
          q0 = np.where(rng.random(S.nK) < abs(xo), np.sign(xo), 0); h0 = np.where(rng.random(S.nK) < abs(yo), np.sign(yo), 0)
          r = x * y - xo * yo
          sup_x = abs(x - xo) + math.sqrt(3) * (lam * abs(q0 - xo) + abs(x - xo) / lam + (S.nK - 1) * lam)
          sup_y = abs(y - yo) + math.sqrt(3) * (lam * abs(h0 - yo) + abs(y - yo) / lam + sum(abs(r - r[np.arange(S.nK) ^ tau]) for tau in range(1, S.nK)) / lam / S.nK)
          worst = max(worst, sup_x.max() / lam, sup_y.max() / lam)
      print("    (5.8): max of sup(|x^-q0|,|y^-h0|)/(sqrt(delta_1) alpha) = %.3f, bound C_K = %.3f" % (worst, 1 + math.sqrt(3) * (3 + 4 * (S.nK - 1))))


if __name__ == "__main__": main()
