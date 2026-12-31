"""Negative control for t_adv.py: the same adversarial families, but d_k uses the base points one level too late (B_1..B_{k-2} instead of
B_1..B_{k-1}).  Then Lemma 3.1(d) has no reason to hold; the test must find violations, otherwise it would be blind."""
import sys
src = open('t_adv.py').read().split('tot = {}; a, b')[0]
old = "k += 1; S[k] = (B.copy(), rem.copy())"; assert src.count(old) == 1
src = src.replace(old, "k += 1; S[k] = (Bold.copy(), rem.copy()); Bold = B.copy()")
old = "sv = []\n"; assert src.count(old) == 1
src = src.replace(old, "sv = []; Bold = B.copy()\n")
exec(src)
fail = {}; ok = 0
for seed in range(int(sys.argv[1]), int(sys.argv[2])):
    try: run(seed); ok += 1
    except AssertionError as e: fail[str(e)] = fail.get(str(e), 0)+1
print('RESULT negative control', sys.argv[1:], 'families without a violation', ok, 'violations', fail)
