"""Case f(k-1)<f(k)<f(k+1): d_- and d_+ have opposite signs, p is large (q=-0.9); finer grid so that many points lie inside bands."""
import types
src = open('test_count.py').read().split("golden = (np.sqrt(5) - 1) / 2")[0].replace('if __name__ != "__main__":\n    run = lambda *a, **k: None\n', '')
exec(src)
golden = (np.sqrt(5) - 1) / 2
v5 = lambda x: 0.10 * np.cos(2 * pi * x) + 0.03 * np.sin(6 * pi * x + 0.4)
f4 = lambda j: {0: 0.0, 1: 2.7, -1: -3.6}.get(j, 2.6)
run("f(k-1)<f(k)<f(k+1)", make(v5, f4, golden, 80., 0.2), 5, 8, 0.2137, sgrid=np.linspace(-0.6, 0.2, 60))
run("f(k-1)<f(k)<f(k+1)", make(v5, f4, golden, 160., -0.2), 8, 13, 0.61, sgrid=np.linspace(-0.6, 0.2, 60))
