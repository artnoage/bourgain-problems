# Geometry of the shapes of Section 2.1 (own code)
import itertools
CORN = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

class Shape:
    def __init__(self, L, ks):
        """ks: dict corner -> k_c"""
        self.L, self.ks = L, dict(ks)
        self.V = [(a, b) for a in range(-L, L+1) for b in range(-L, L+1)
                  if all(c[0]*a+c[1]*b <= 2*L-ks[c] for c in CORN)]
        self.Vs = set(self.V)
        self.Z = [x for x in self.V if any(y not in self.Vs for y in nb(x))]
        self.Zs = set(self.Z)
        self.Vo = [x for x in self.V if x not in self.Zs]
        self.Vos = set(self.Vo)
        self.front, self.a = {}, {}
        for c in CORN:
            k = ks[c]
            self.front[c] = [(c[0]*(L-i), c[1]*(L-k+i)) for i in range(k+1)]
            self.a[c] = [(c[0]*(L-i-1), c[1]*(L-k+i)) for i in range(k)]
        fr = set(x for c in CORN for x in self.front[c])
        self.side = [z for z in self.Z if z not in fr]
        self.n = {}
        for z in self.side:
            self.n[z] = [y for y in nb(z) if y in self.Vs and max(abs(y[0]), abs(y[1])) == L-1]
        d = {z: 0 for z in self.Z}
        lay = list(self.Z)
        self.Y = []
        for r in (1, 2):
            new = []
            for x in lay:
                for y in nb(x):
                    if y in self.Vs and y not in d:
                        d[y] = r; new.append(y); self.Y.append(y)
            lay = new
        self.Z1 = [y for y in self.Vo if any(z in self.Zs for z in nb(y))]

    def cut(self, c):
        ks = dict(self.ks); ks[c] += 1
        return Shape(self.L, ks)

def nb(x):
    a, b = x
    return [(a+1, b), (a-1, b), (a, b+1), (a, b-1)]

def l1balls_Y(sh):
    """Y by the definition: y in V° with l1-distance (in Z^2) to Z at most 2"""
    out = set()
    for z in sh.Z:
        for dx in range(-2, 3):
            for dy in range(-2+abs(dx), 3-abs(dx)):
                y = (z[0]+dx, z[1]+dy)
                if y in sh.Vos: out.add(y)
    return out

def check(L, K):
    for ks in itertools.product((K, K+1), repeat=4):
        kd = dict(zip(CORN, ks))
        s = Shape(L, kd)
        inn = lambda x: max(abs(x[0]), abs(x[1]))
        assert (0, 0) in s.Vos
        # Y
        Yd = l1balls_Y(s)
        assert set(s.Y) == Yd, (len(s.Y), len(Yd))
        for c in CORN:
            f, a = s.front[c], s.a[c]
            assert all(x in s.Zs for x in f) and all(y in s.Vos for y in a)             # G1
            for i, ai in enumerate(a):
                zz = [y for y in nb(ai) if y in s.Zs]
                assert set(zz) == {f[i], f[i+1]}
                assert all(y in s.Vos for y in nb(ai) if y not in zz)
                assert all(y in Yd for y in nb(ai) if y not in zz) and ai in Yd
        for c in CORN:
            for c2 in CORN:
                if c != c2:
                    assert min(abs(x[0]-y[0])+abs(x[1]-y[1]) for x in s.front[c] for y in s.front[c2]) >= L
        for z in s.side:                                                                   # G2
            assert inn(z) == L and len(s.n[z]) == 1
            n = s.n[z][0]
            assert n in s.Vos and [y for y in nb(n) if y in s.Zs] == [z]
            assert all(y in Yd for y in nb(n) if y != z) and n in Yd
        Z1 = set(y for c in CORN for y in s.a[c]) | set(s.n[z][0] for z in s.side)          # G3
        assert set(s.Z1) == Z1
        assert max(L-inn(x) for x in list(s.Z)+list(s.Y)) <= 12
        assert len(s.Z) <= 8*L and len(s.Y) <= 200*L and len(s.V) <= 5*L*L
        for z in s.Z:   # neighbours in V of a point of Z are in Z u Z1 subset Z u Y
            assert all((y in s.Zs) or (y in Z1) for y in nb(z) if y in s.Vs)
        Vo2 = set((a, b) for a in range(-L+1, L) for b in range(-L+1, L)
                  if all(c[0]*a+c[1]*b <= 2*L-kd[c]-1 for c in CORN))                       # G4
        assert Vo2 == s.Vos
        for x in s.Vo:
            for j in (0, 1):
                if x[j]:
                    y = list(x); y[j] -= 1 if x[j] > 0 else -1
                    assert tuple(y) in s.Vos
        for c in CORN:                                                                      # G5
            if kd[c] == K:
                t = s.cut(c)
                assert t.Vs == s.Vs-set(s.front[c])
                f2 = t.front[c]
                assert f2[1:-1] == s.a[c]
                assert f2[0] == (s.front[c][0][0], s.front[c][0][1]-c[1])
                assert f2[-1] == (s.front[c][-1][0]-c[0], s.front[c][-1][1])
                assert s.Vos <= t.Vs
    return True

if __name__ == '__main__':
    for L in (100, 101):
        print(L, check(L, 20))
