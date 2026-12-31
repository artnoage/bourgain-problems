"""w(S) and spans for all subsets S of a list A (see b3_lemma31_32_33.py)"""
from fractions import Fraction as Fr


def w_table(G, A, V=1):
    """w(S) = sum_{n in {-1,0,1}^S} 2^{-|n|} 1{sum n_b b in V}, for all S (bit mask over the list A)"""
    n = len(A)
    # distribution vector for each S, built recursively
    tab = [None] * (1 << n)
    base = [Fr(0)] * G.n
    base[0] = Fr(1)
    tab[0] = base
    Vm = G.members(V)
    w = [None] * (1 << n)
    w[0] = Fr(1)
    for S in range(1, 1 << n):
        l = S & -S
        b = A[l.bit_length() - 1]
        prev = tab[S ^ l]
        cur = list(prev)
        nb = G.neg[b]
        for x, v in enumerate(prev):
            if v:
                cur[G.addt[x][b]] += v / 2
                cur[G.addt[x][nb]] += v / 2
        tab[S] = cur
        w[S] = sum(cur[v] for v in Vm)
    return w


def spans(G, A, V=1):
    n = len(A)
    sp = [None] * (1 << n)
    sp[0] = V
    for S in range(1, 1 << n):
        l = S & -S
        sp[S] = G.join1(sp[S ^ l], A[l.bit_length() - 1])
    return sp
