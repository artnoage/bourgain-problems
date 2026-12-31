import itertools


def quasi_independent(G, Q):
    for n in itertools.product((-1, 0, 1), repeat=len(Q)):
        if any(n):
            s = G.zero
            for k, e in zip(Q, n):
                if e == 1:
                    s = G.add[s, k]
                elif e == -1:
                    s = G.sub[s, k]
            if s == G.zero:
                return False
    return True


def all_subgroups(G):
    """all subgroups, by adding generators one at a time"""
    done = {frozenset([G.zero])}
    front = list(done)
    while front:
        new = []
        for U in front:
            for k in range(G.n):
                if k not in U:
                    W = frozenset(int(x) for x in G.gen(list(U) + [k]))
                    if W not in done:
                        done.add(W)
                        new.append(W)
        front = new
    return [set(U) for U in done]
